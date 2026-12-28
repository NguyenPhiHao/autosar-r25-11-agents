from __future__ import annotations

from pathlib import Path

from config import AUTOSAR_OUT_DIR, load_prompt, module_state_dir, read_text, render
from file_parser import parse_and_write_files
from llm_client import GeminiRunner


def collect_generated_code(module: str) -> str:
    mod_state = module_state_dir(module)
    chunks: list[str] = []
    # Prefer actual generated C/H files under autosar-r25-11/STM32F407VG/
    mcu_dir = AUTOSAR_OUT_DIR / "STM32F407VG"
    if mcu_dir.exists():
        for f in sorted(mcu_dir.rglob("*")):
            if f.is_file() and f.suffix.lower() in {".c", ".h"} and module.lower() in f.as_posix().lower():
                rel = f.relative_to(AUTOSAR_OUT_DIR).as_posix()
                chunks.append(f"### FILE: {rel}\n```c\n{f.read_text(encoding='utf-8', errors='replace')}\n```")
    if chunks:
        return "\n\n".join(chunks)
    return read_text(mod_state / "03_generated_code.md")


def run(runner: GeminiRunner, module: str, build_log: Path | None = None) -> Path:
    mod_state = module_state_dir(module)
    print(f"[ReviewAgent] Auditing AUTOSAR R25-11 & MISRA compliance for {module}...")
    prompt = render(load_prompt("04_code_reviewer.md"), {
        "MODULE_NAME": module,
        "SPEC_SHEET_OUTPUT": read_text(mod_state / "01_spec_r25_11.md"),
        "ARCHITECTURE_OUTPUT": read_text(mod_state / "02_hw_arch.md"),
        "GENERATED_CODE": collect_generated_code(module),
        "BUILD_LOG": read_text(build_log, "No build log provided."),
    })
    result = runner.generate(prompt)
    out_file = mod_state / "04_review_report.md"
    out_file.write_text(result, encoding="utf-8")
    patched = parse_and_write_files(result, AUTOSAR_OUT_DIR)
    print(f"[ReviewAgent] Saved -> {out_file} ({len(patched)} patched files)")
    return out_file
