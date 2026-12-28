from __future__ import annotations

import argparse
from pathlib import Path

from config import (
    AUTOSAR_OUT_DIR,
    DOCS_AUTOSAR_DIR,
    DOCS_MCU_DIR,
    load_module_layer_prompt,
    load_prompt,
    load_settings,
    load_system_prompt,
    module_state_dir,
    parse_range,
    read_text,
    render,
)
from file_parser import parse_and_write_files
from llm_client import GeminiRunner
from pdf_chunker import extract_pdf_text

try:
    from excel_reader import find_module_excel, workbook_to_markdown
except Exception:
    find_module_excel = None  # type: ignore
    workbook_to_markdown = None  # type: ignore


def collect_code(module: str, layer_filter: str | None = None) -> str:
    mcu_dir = AUTOSAR_OUT_DIR / "STM32F407VG"
    chunks: list[str] = []
    if mcu_dir.exists():
        for f in sorted(mcu_dir.rglob("*")):
            if f.is_file() and f.suffix.lower() in {".c", ".h"} and module.lower() in f.as_posix().lower():
                if layer_filter and layer_filter.lower() not in f.as_posix().lower():
                    continue
                rel = f.relative_to(AUTOSAR_OUT_DIR).as_posix()
                chunks.append(f"### FILE: {rel}\n```c\n{f.read_text(encoding='utf-8', errors='replace')}\n```")
    return "\n\n".join(chunks) if chunks else "[MISSING_IN_CONTEXT: no generated C/H files yet]"


def collect_specs_compact(module: str, mod_state: Path) -> str:
    """Prefer approved Excel spec (compact, saves tokens); fall back to Phase 1 markdown files."""
    if find_module_excel and workbook_to_markdown:
        xlsx = find_module_excel(module)
        if xlsx and xlsx.exists():
            print(f"  [CONTEXT] Using compact Excel spec -> {xlsx.name}")
            return workbook_to_markdown(xlsx)

    parts = []
    for name in ("01_spec_r25_11.md", "01_sws_meta.md", "02_sws_errors.md", "03_sws_apis.md", "04_sws_ecuc.md"):
        p = mod_state / name
        if p.exists():
            parts.append(f"## {name}\n" + p.read_text(encoding="utf-8", errors="replace"))
    return "\n\n".join(parts) if parts else "[MISSING_IN_CONTEXT: run A00 Excel Spec or A01-A04 first]"


def collect_arch_compact(mod_state: Path) -> str:
    # Prefer consolidated 08_arch_3layer.md if present to avoid duplicating 05/06/07 tokens
    consolidated = mod_state / "08_arch_3layer.md"
    if consolidated.exists():
        return f"## 08_arch_3layer.md\n" + consolidated.read_text(encoding="utf-8", errors="replace")
    parts = []
    for name in ("02_hw_arch.md", "05_rm0090_notes.md", "06_svd_regmap.md", "07_clock_nvic.md"):
        p = mod_state / name
        if p.exists():
            parts.append(f"## {name}\n" + p.read_text(encoding="utf-8", errors="replace"))
    return "\n\n".join(parts) if parts else "[MISSING_IN_CONTEXT: run Phase 2 arch agents first]"


def resolve_sws_pdf(sws_pdf: Path | None) -> Path | None:
    if sws_pdf is None:
        return None
    if sws_pdf.exists():
        return sws_pdf
    for hit in DOCS_AUTOSAR_DIR.rglob(sws_pdf.name):
        if hit.is_file():
            return hit
    return None


def execute_agent(
    runner: GeminiRunner,
    *,
    agent_id: str,
    agent_name: str,
    prompt_file: str,
    output_file: str,
    ctx_type: str,
    writes_code: bool,
    module: str,
    sws_pdf: Path | None = None,
    sws_pages: str = "1-50",
    rm_pdf: Path | None = None,
    rm_pages: str = "1-10",
    svd_path: Path | None = None,
    build_log: Path | None = None,
    max_chars: int = 45_000,
) -> Path:
    mod_state = module_state_dir(module)

    if ctx_type == "sws":
        pdf = resolve_sws_pdf(sws_pdf)
        if not pdf:
            raise SystemExit(f"[A{agent_id}] Missing SWS PDF '{sws_pdf}' in {DOCS_AUTOSAR_DIR}")
        s, e = parse_range(sws_pages)
        context = extract_pdf_text(pdf, s, e, max_chars=max_chars)
    elif ctx_type == "rm":
        rm = rm_pdf or (DOCS_MCU_DIR / "rm0090.pdf")
        s, e = parse_range(rm_pages)
        context = extract_pdf_text(rm, s, e, max_chars=max_chars) if rm.exists() else "[MISSING_IN_CONTEXT: rm0090.pdf]"
    elif ctx_type == "svd":
        svd = svd_path or (DOCS_MCU_DIR / "STM32F407.svd")
        context = read_text(svd)[:max_chars]
    elif ctx_type == "hw_arch":
        context = collect_specs_compact(module, mod_state) + "\n\n" + collect_arch_compact(mod_state)
    elif ctx_type.startswith("layer_"):
        layer_key = ctx_type.split("_", 1)[1]
        layer_prompt = load_module_layer_prompt(module, layer_key)
        context = (
            collect_specs_compact(module, mod_state)
            + "\n\n"
            + collect_arch_compact(mod_state)
            + (f"\n\n## 1-to-1 File Prompts ({layer_key})\n" + layer_prompt if layer_prompt else "")
        )
    elif ctx_type == "review":
        context = collect_specs_compact(module, mod_state) + "\n\n" + collect_code(module)
    elif ctx_type == "build":
        context = collect_code(module) + "\n\n## BUILD LOG\n" + read_text(build_log, "No build log provided.")
    else:
        context = collect_specs_compact(module, mod_state) + "\n\n" + collect_code(module)

    print(f"[Agent {agent_id} - {agent_name}] Running for {module}...")
    prompt = render(load_prompt(prompt_file), {
        "MODULE_NAME": module,
        "CONTEXT_DATA": context,
    })
    result = runner.generate(prompt)
    out_file = mod_state / output_file
    out_file.write_text(result, encoding="utf-8")

    if writes_code:
        AUTOSAR_OUT_DIR.mkdir(parents=True, exist_ok=True)
        written = parse_and_write_files(result, AUTOSAR_OUT_DIR)
        print(f"[Agent {agent_id}] Wrote {len(written)} code/test files -> {AUTOSAR_OUT_DIR}")

    print(f"[Agent {agent_id}] Saved -> {out_file}")
    return out_file


def run_standalone_cli(run_fn, agent_id: str, agent_name: str) -> None:
    parser = argparse.ArgumentParser(description=f"Standalone Agent {agent_id}: {agent_name}")
    parser.add_argument("--module", required=True, help="Module name, e.g. Port, Dio")
    parser.add_argument("--sws-pdf", type=Path)
    parser.add_argument("--sws-pages", default="1-50")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_MCU_DIR / "rm0090.pdf")
    parser.add_argument("--rm-pages", default="1-10")
    parser.add_argument("--svd", type=Path, default=DOCS_MCU_DIR / "STM32F407.svd")
    parser.add_argument("--build-log", type=Path)
    args = parser.parse_args()

    api_key, model = load_settings()
    runner = GeminiRunner(api_key=api_key, primary_model=model, system_prompt=load_system_prompt())
    run_fn(
        runner,
        args.module,
        sws_pdf=args.sws_pdf,
        sws_pages=args.sws_pages,
        rm_pdf=args.rm_pdf,
        rm_pages=args.rm_pages,
        svd_path=args.svd,
        build_log=args.build_log,
    )
