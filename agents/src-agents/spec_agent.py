from __future__ import annotations

from pathlib import Path

from config import DOCS_AUTOSAR_DIR, load_prompt, module_state_dir, parse_range, render
from llm_client import GeminiRunner
from pdf_chunker import extract_pdf_text


def resolve_sws_pdf(sws_arg: Path | None) -> Path | None:
    if sws_arg is None:
        return None
    if sws_arg.exists():
        return sws_arg
    for match in DOCS_AUTOSAR_DIR.rglob(sws_arg.name):
        if match.is_file():
            return match
    return None


def run(runner: GeminiRunner, module: str, sws_pdf: Path | None, sws_pages: str) -> Path:
    sws_path = resolve_sws_pdf(sws_pdf)
    if not sws_path:
        raise SystemExit(f"[SpecAgent] Cannot find SWS PDF '{sws_pdf}' under {DOCS_AUTOSAR_DIR}")

    s, e = parse_range(sws_pages)
    print(f"[SpecAgent] Extracting R25-11 SWS for {module} from {sws_path.name} (pages {s}-{e})...")
    sws_text = extract_pdf_text(sws_path, s, e)
    prompt = render(load_prompt("01_spec_extractor.md"), {
        "MODULE_NAME": module,
        "AUTOSAR_SWS_CONTEXT": sws_text,
    })
    out_file = module_state_dir(module) / "01_spec_r25_11.md"
    out_file.write_text(runner.generate(prompt), encoding="utf-8")
    print(f"[SpecAgent] Saved -> {out_file}")
    return out_file
