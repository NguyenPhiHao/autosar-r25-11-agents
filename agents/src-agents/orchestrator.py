from __future__ import annotations

import argparse
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

from file_parser import parse_and_write_files
from pdf_chunker import extract_pdf_text

# Paths aligned strictly with agents/prompts-sys/00_system_repo.md
AGENTS_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = AGENTS_DIR.parent

ENV_FILE = REPO_ROOT / "env" / ".env"
PROMPTS_SYS_DIR = AGENTS_DIR / "prompts-sys"
PROMPTS_AGENTS_DIR = AGENTS_DIR / "prompts-agents"
PROMPTS_R25_DIR = AGENTS_DIR / "prompts-autosar-r25-11"
DOCS_AUTOSAR_DIR = AGENTS_DIR / "autosar-docs" / "docs-autosar" / "autosar_r25_11"
DOCS_MCU_DIR = AGENTS_DIR / "autosar-docs" / "docs-microcontrller"
STATE_DIR = AGENTS_DIR / "state"
AUTOSAR_OUT_DIR = REPO_ROOT / "autosar-r25-11"


def load_prompt(filename: str) -> str:
    path = PROMPTS_AGENTS_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing prompt file: {path}")
    return path.read_text(encoding="utf-8")


def load_module_layer_prompt(module: str, layer: str) -> str:
    """Optionally load module-specific layer prompt from prompts-autosar-r25-11/."""
    mod = module.lower()
    folder_map = {
        "HLD": PROMPTS_R25_DIR / "autosar-HLD" / f"{mod}-autosar-HLD",
        "IPC": PROMPTS_R25_DIR / "autosar-IPC" / f"{mod}-autosar-IPC",
        "IP": PROMPTS_R25_DIR / "autosar-IP" / f"{mod}-autosar-IP",
    }
    target = folder_map.get(layer.upper())
    if target and target.is_dir():
        parts = [p.read_text(encoding="utf-8", errors="replace") for p in sorted(target.glob("*.md"))]
        return "\n\n".join(parts)
    if target and target.is_file():
        return target.read_text(encoding="utf-8", errors="replace")
    return ""


def render(template: str, variables: dict[str, str]) -> str:
    out = template
    for key, val in variables.items():
        out = out.replace(f"{{{{{key}}}}}", val)
    return out


def call_gemini(client: genai.Client, model: str, system_prompt: str, user_prompt: str) -> str:
    response = client.models.generate_content(
        model=model,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.1,
        ),
    )
    return response.text or ""


def read_text_if_exists(path: Path | None, fallback: str = "[MISSING_IN_CONTEXT]") -> str:
    if path is None or not path.exists():
        return fallback
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> None:
    load_dotenv(ENV_FILE)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-pro").strip()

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
    parser.add_argument("--sws-pdf", type=Path, help="PDF filename or path under autosar_r25_11/")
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
        sws_path = args.sws_pdf
        if sws_path and not sws_path.exists():
            alt = DOCS_AUTOSAR_DIR / sws_path.name
            if alt.exists():
                sws_path = alt
        if not sws_path or not sws_path.exists():
            raise SystemExit(
                f"Step 1 requires an existing AUTOSAR R25-11 PDF.\n"
                f"Place your PDF inside: {DOCS_AUTOSAR_DIR}"
            )
        s, e = parse_range(args.sws_pages)
        print(f"[Agent 1] Extracting R25-11 spec for {module} (pages {s}-{e})...")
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