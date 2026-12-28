from __future__ import annotations

import argparse
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from file_parser import parse_and_write_files
from pdf_chunker import extract_pdf_text

# Paths aligned with 4-root layout:
#   env/
#   docs/docs-autosar/autosar_r25_11/
#   docs/docs-microcontrller/
#   agents/{prompts-sys, prompts-agents, prompts-autosar-r25-11, src-agents, state}
#   autosar-r25-11/STM32F407VG/

AGENTS_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = AGENTS_DIR.parent

ENV_FILE = REPO_ROOT / "env" / ".env"
PROMPTS_SYS_DIR = AGENTS_DIR / "prompts-sys"
PROMPTS_AGENTS_DIR = AGENTS_DIR / "prompts-agents"
PROMPTS_R25_DIR = AGENTS_DIR / "prompts-autosar-r25-11"
DOCS_AUTOSAR_DIR = REPO_ROOT / "docs" / "docs-autosar" / "autosar_r25_11"
DOCS_MCU_DIR = REPO_ROOT / "docs" / "docs-microcontrller"
STATE_DIR = AGENTS_DIR / "state"
AUTOSAR_OUT_DIR = REPO_ROOT / "autosar-r25-11"

DEFAULT_FALLBACK_MODELS = [
    "gemini-3.7-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
]


def load_prompt(filename: str) -> str:
    path = PROMPTS_AGENTS_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing prompt file: {path}")
    return path.read_text(encoding="utf-8")


def resolve_sws_pdf(sws_arg: Path | None) -> Path | None:
    """Resolve explicit path or search recursively under docs/docs-autosar/autosar_r25_11/."""
    if sws_arg is None:
        return None
    if sws_arg.exists():
        return sws_arg
    for match in DOCS_AUTOSAR_DIR.rglob(sws_arg.name):
        if match.is_file():
            return match
    return None


def load_module_layer_prompt(module: str, layer: str) -> str:
    """Load 1-to-1 file prompts recursively from prompts-autosar-r25-11/autosar-<LAYER>/<module>/{inc,src}/."""
    mod = module.lower()
    lyr = layer.upper()
    candidates = [
        PROMPTS_R25_DIR / f"autosar-{lyr}" / mod,
        PROMPTS_R25_DIR / f"autosar-{lyr}" / f"{mod}-autosar-{lyr}",
    ]
    parts: list[str] = []
    for base in candidates:
        if not base.is_dir():
            continue
        for md_file in sorted(base.rglob("*.md")):
            rel = md_file.relative_to(base).as_posix()
            parts.append(f"#### File Prompt: {rel}\n" + md_file.read_text(encoding="utf-8", errors="replace"))
    return "\n\n".join(parts)


def render(template: str, variables: dict[str, str]) -> str:
    out = template
    for key, val in variables.items():
        out = out.replace(f"{{{{{key}}}}}", val)
    return out


def call_gemini(client: genai.Client, primary_model: str, system_prompt: str, user_prompt: str) -> str:
    """Call Gemini with automatic retry and fallback models on transient 503/429 errors."""
    models_to_try = [primary_model] + [m for m in DEFAULT_FALLBACK_MODELS if m != primary_model]
    last_err: Exception | None = None

    for model in models_to_try:
        for attempt in range(1, 3):
            try:
                print(f"  -> Calling {model} (attempt {attempt})...")
                response = client.models.generate_content(
                    model=model,
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                        temperature=0.1,
                    ),
                )
                return response.text or ""
            except errors.APIError as exc:
                last_err = exc
                code = getattr(exc, "code", None)
                if code in (429, 500, 503, 504):
                    print(f"  [WARN] {model} returned HTTP {code}. Retrying/falling back...")
                    time.sleep(2 * attempt)
                    continue
                raise

    raise RuntimeError(f"All Gemini models failed due to transient errors. Last error: {last_err}")


def read_text_if_exists(path: Path | None, fallback: str = "[MISSING_IN_CONTEXT]") -> str:
    if path is None or not path.exists():
        return fallback
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> None:
    load_dotenv(ENV_FILE)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()

    if not api_key or api_key == "your_api_key_here":
        raise SystemExit(f"GEMINI_API_KEY is missing or placeholder in {ENV_FILE}")

    parser = argparse.ArgumentParser(description="AUTOSAR R25-11 Multi-Agent Pipeline")
    parser.add_argument("--module", required=True, help="Module name, e.g. Dio, Port, Mcu")
    parser.add_argument(
        "--step",
        choices=["1", "2", "3", "4", "5", "all"],
        default="1",
        help="Pipeline step (1=Spec, 2=Arch, 3=Code, 4=Review, 5=Test/RTM, all=1->5)",
    )
    parser.add_argument("--sws-pdf", type=Path, help="SWS PDF filename (e.g. AUTOSAR_CP_SWS_PortDriver.pdf) or full path")
    parser.add_argument("--sws-pages", default="1-50", help="Page range for SWS PDF, e.g. 10-45")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_MCU_DIR / "rm0090.pdf", help="Path to rm0090.pdf")
    parser.add_argument("--rm-pages", default="1-10", help="Page range for rm0090.pdf, e.g. 268-286")
    parser.add_argument("--svd", type=Path, default=DOCS_MCU_DIR / "STM32F407.svd", help="Path to STM32F407.svd")
    parser.add_argument("--layer", default="ALL", help="Target layer for step 3 (IP_MCAL, IPC_MCAL, HLD-MCAL, Config, ALL)")
    parser.add_argument("--build-log", type=Path, help="Optional compiler log file for step 4")
    args = parser.parse_args()

    def parse_range(spec: str) -> tuple[int, int]:
        parts = spec.split("-", maxsplit=1)
        return (int(parts[0]), int(parts[1])) if len(parts) == 2 else (int(parts[0]), int(parts[0]))

    module = args.module
    mod_state = STATE_DIR / module.lower()
    mod_state.mkdir(parents=True, exist_ok=True)
    AUTOSAR_OUT_DIR.mkdir(parents=True, exist_ok=True)

    system_prompt = load_prompt("00_system_master.md")
    repo_tree_note = read_text_if_exists(PROMPTS_SYS_DIR / "00_system_repo.md", "")
    if repo_tree_note:
        system_prompt += "\n\n## REPOSITORY STRUCTURE (00_system_repo.md)\n```\n" + repo_tree_note + "\n```"

    client = genai.Client(api_key=api_key)

    spec_file = mod_state / "01_spec_r25_11.md"
    arch_file = mod_state / "02_hw_arch.md"
    code_file = mod_state / "03_generated_code.md"
    review_file = mod_state / "04_review_report.md"
    test_file = mod_state / "05_test_and_rtm.md"

    steps = ["1", "2", "3", "4", "5"] if args.step == "all" else [args.step]

    if "1" in steps:
        sws_path = resolve_sws_pdf(args.sws_pdf)
        if not sws_path:
            raise SystemExit(
                f"Step 1 could not find SWS PDF '{args.sws_pdf}'.\n"
                f"Searched inside: {DOCS_AUTOSAR_DIR}"
            )
        s, e = parse_range(args.sws_pages)
        print(f"[Agent 1] Extracting R25-11 spec for {module} from {sws_path.name} (pages {s}-{e})...")
        sws_text = extract_pdf_text(sws_path, s, e)
        prompt = render(load_prompt("01_spec_extractor.md"), {
            "MODULE_NAME": module,
            "AUTOSAR_SWS_CONTEXT": sws_text,
        })
        result = call_gemini(client, model, system_prompt, prompt)
        spec_file.write_text(result, encoding="utf-8")
        print(f"[Agent 1] Saved -> {spec_file}")

    if "2" in steps:
        print(f"[Agent 2] Mapping STM32F407VG registers for {module}...")
        rm_text = "[MISSING_IN_CONTEXT: rm0090.pdf not found]"
        if args.rm_pdf.exists():
            rs, re_ = parse_range(args.rm_pages)
            rm_text = extract_pdf_text(args.rm_pdf, rs, re_)
        svd_text = read_text_if_exists(args.svd)[:60_000]
        prompt = render(load_prompt("02_hw_architect.md"), {
            "MODULE_NAME": module,
            "SPEC_SHEET_OUTPUT": read_text_if_exists(spec_file),
            "RM0090_CONTEXT": rm_text,
            "SVD_CONTEXT": svd_text,
            "EXISTING_HEADERS_CONTEXT": "[MISSING_IN_CONTEXT: add common headers if needed]",
        })
        result = call_gemini(client, model, system_prompt, prompt)
        arch_file.write_text(result, encoding="utf-8")
        print(f"[Agent 2] Saved -> {arch_file}")

    if "3" in steps:
        print(f"[Agent 3] Generating C code ({args.layer}) for {module}...")
        extra_layer_notes = []
        for lyr in ("IP", "IPC", "HLD"):
            if args.layer.upper() == "ALL" or lyr in args.layer.upper():
                note = load_module_layer_prompt(module, lyr)
                if note:
                    extra_layer_notes.append(f"### Module Prompt ({lyr})\n{note}")
        arch_ctx = read_text_if_exists(arch_file)
        if extra_layer_notes:
            arch_ctx += "\n\n" + "\n\n".join(extra_layer_notes)

        prompt = render(load_prompt("03_code_generator.md"), {
            "MODULE_NAME": module,
            "TARGET_LAYER": args.layer,
            "SPEC_SHEET_OUTPUT": read_text_if_exists(spec_file),
            "ARCHITECTURE_OUTPUT": arch_ctx,
            "COMMON_HEADERS_CONTEXT": "[MISSING_IN_CONTEXT: supply Std_Types.h/Det.h if needed]",
        })
        result = call_gemini(client, model, system_prompt, prompt)
        code_file.write_text(result, encoding="utf-8")
        written = parse_and_write_files(result, AUTOSAR_OUT_DIR)
        print(f"[Agent 3] Saved report -> {code_file} ({len(written)} C/H files written to {AUTOSAR_OUT_DIR})")

    if "4" in steps:
        print(f"[Agent 4] Reviewing generated code for {module}...")
        prompt = render(load_prompt("04_code_reviewer.md"), {
            "MODULE_NAME": module,
            "SPEC_SHEET_OUTPUT": read_text_if_exists(spec_file),
            "ARCHITECTURE_OUTPUT": read_text_if_exists(arch_file),
            "GENERATED_CODE": read_text_if_exists(code_file),
            "BUILD_LOG": read_text_if_exists(args.build_log, "No build log provided."),
        })
        result = call_gemini(client, model, system_prompt, prompt)
        review_file.write_text(result, encoding="utf-8")
        patched = parse_and_write_files(result, AUTOSAR_OUT_DIR)
        print(f"[Agent 4] Saved review -> {review_file} ({len(patched)} patched files written)")

    if "5" in steps:
        print(f"[Agent 5] Generating Unit Tests & RTM for {module}...")
        approved = read_text_if_exists(review_file) if review_file.exists() else read_text_if_exists(code_file)
        prompt = render(load_prompt("05_test_and_trace.md"), {
            "MODULE_NAME": module,
            "SPEC_SHEET_OUTPUT": read_text_if_exists(spec_file),
            "APPROVED_CODE": approved,
        })
        result = call_gemini(client, model, system_prompt, prompt)
        test_file.write_text(result, encoding="utf-8")
        written = parse_and_write_files(result, AUTOSAR_OUT_DIR)
        print(f"[Agent 5] Saved RTM/Tests -> {test_file} ({len(written)} test files written)")


if __name__ == "__main__":
    main()