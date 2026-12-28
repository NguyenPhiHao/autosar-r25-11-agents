from __future__ import annotations

from pathlib import Path

from config import DOCS_MCU_DIR, load_prompt, module_state_dir, parse_range, read_text, render
from llm_client import GeminiRunner
from pdf_chunker import extract_pdf_text


def run(
    runner: GeminiRunner,
    module: str,
    rm_pdf: Path | None = None,
    rm_pages: str = "1-10",
    svd_path: Path | None = None,
) -> Path:
    mod_state = module_state_dir(module)
    spec_file = mod_state / "01_spec_r25_11.md"
    rm_file = rm_pdf or (DOCS_MCU_DIR / "rm0090.pdf")
    svd_file = svd_path or (DOCS_MCU_DIR / "STM32F407.svd")

    print(f"[ArchAgent] Mapping STM32F407VG registers for {module}...")
    rm_text = "[MISSING_IN_CONTEXT: rm0090.pdf not found]"
    if rm_file.exists():
        rs, re_ = parse_range(rm_pages)
        rm_text = extract_pdf_text(rm_file, rs, re_)

    prompt = render(load_prompt("02_hw_architect.md"), {
        "MODULE_NAME": module,
        "SPEC_SHEET_OUTPUT": read_text(spec_file),
        "RM0090_CONTEXT": rm_text,
        "SVD_CONTEXT": read_text(svd_file)[:60_000],
        "EXISTING_HEADERS_CONTEXT": "[MISSING_IN_CONTEXT: add common headers if needed]",
    })
    out_file = mod_state / "02_hw_arch.md"
    out_file.write_text(runner.generate(prompt), encoding="utf-8")
    print(f"[ArchAgent] Saved -> {out_file}")
    return out_file
