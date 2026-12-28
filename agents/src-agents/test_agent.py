from __future__ import annotations

from pathlib import Path

from config import AUTOSAR_OUT_DIR, load_prompt, module_state_dir, read_text, render
from file_parser import parse_and_write_files
from llm_client import GeminiRunner
from review_agent import collect_generated_code


def run(runner: GeminiRunner, module: str) -> Path:
    mod_state = module_state_dir(module)
    print(f"[TestAgent] Generating Unit Tests & RTM for {module}...")
    prompt = render(load_prompt("05_test_and_trace.md"), {
        "MODULE_NAME": module,
        "SPEC_SHEET_OUTPUT": read_text(mod_state / "01_spec_r25_11.md"),
        "APPROVED_CODE": collect_generated_code(module),
    })
    result = runner.generate(prompt)
    out_file = mod_state / "05_test_and_rtm.md"
    out_file.write_text(result, encoding="utf-8")
    written = parse_and_write_files(result, AUTOSAR_OUT_DIR)
    print(f"[TestAgent] Saved -> {out_file} ({len(written)} test files written)")
    return out_file
