from __future__ import annotations

import argparse
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

from file_parser import parse_and_write_files
from pdf_chunker import extract_pdf_text

# Layout:
#   <REPO_ROOT>/
#     ├── .env
#     ├── agents/
#     │   ├── prompts/
#     │   ├── src/
#     │   ├── docs/
#     │   └── state/
#     └── autosar/
#         └── STM32F407VG/

AGENTS_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = AGENTS_DIR.parent
PROMPTS_DIR = AGENTS_DIR / "prompts"
DOCS_DIR = AGENTS_DIR / "docs"
STATE_DIR = AGENTS_DIR / "state"
AUTOSAR_OUT_DIR = REPO_ROOT / "autosar"


def load_prompt(filename: str) -> str:
    path = PROMPTS_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing prompt file: {path}")
    return path.read_text(encoding="utf-8")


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
    load_dotenv(REPO_ROOT / ".env")
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-pro").strip()

    if not api_key or api_key == "your_api_key_here":
        raise SystemExit("GEMINI_API_KEY is missing or still placeholder in .env")

    parser = argparse.ArgumentParser(description="AUTOSAR R25-11 Multi-Agent Pipeline")
    parser.add_argument("--module", required=True, help="Module name, e.g. Dio, Port, Mcu")
    parser.add_argument(
        "--step",
        choices=["1", "2", "3", "4", "5", "all"],
        default="1",
        help="Pipeline step (1=Spec, 2=Arch, 3=Code, 4=Review, 5=Test/RTM, all=1->5)",
    )
    parser.add_argument("--sws-pdf", type=Path, help="Path to AUTOSAR R25-11 SWS PDF")
    parser.add_argument("--sws-pages", default="1-50", help="Page range for SWS PDF, e.g. 10-45")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_DIR / "rm0090.pdf", help="Path to rm0090.pdf")
    parser.add_argument("--rm-pages", default="1-10", help="Page range for rm0090.pdf, e.g. 268-286")
    parser.add_argument("--svd", type=Path, default=DOCS_DIR / "STM32F407.svd", help="Path to STM32F407.svd")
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
    client = genai.Client(api_key=api_key)

    spec_file = mod_state / "01_spec_r25_11.md"
    arch_file = mod_state / "02_hw_arch.md"
    code_file = mod_state / "03_generated_code.md"
    review_file = mod_state / "04_review_report.md"
    test_file = mod_state / "05_test_and_rtm.md"

    steps = ["1", "2", "3", "4", "5"] if args.step == "all" else [args.step]

    if "1" in steps:
        if not args.sws_pdf or not args.sws_pdf.exists():
            raise SystemExit(
                f"Step 1 requires --sws-pdf pointing to an existing AUTOSAR R25-11 PDF.\n"
                f"Put your PDF inside: {DOCS_DIR / 'autosar_r25_11'}"
            )
        s, e = parse_range(args.sws_pages)
        print(f"[Agent 1] Extracting R25-11 spec for {module} (pages {s}-{e})...")
        sws_text = extract_pdf_text(args.sws_pdf, s, e)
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
        prompt = render(load_prompt("03_code_generator.md"), {
            "MODULE_NAME": module,
            "TARGET_LAYER": args.layer,
            "SPEC_SHEET_OUTPUT": read_text_if_exists(spec_file),
            "ARCHITECTURE_OUTPUT": read_text_if_exists(arch_file),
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