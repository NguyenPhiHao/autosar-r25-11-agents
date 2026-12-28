from __future__ import annotations

import argparse
from pathlib import Path

from agent_runtime import collect_specs_compact
from config import (
    DOCS_MCU_DIR,
    REPO_ROOT,
    load_prompt,
    load_settings,
    load_system_prompt,
    module_state_dir,
    parse_range,
    read_text,
    render,
)
from llm_client import GeminiRunner
from pdf_chunker import extract_pdf_text


def main() -> None:
    parser = argparse.ArgumentParser(description="AUTOSAR R25-11 SAD (Software Architecture Design) Agent")
    parser.add_argument("--module", required=True, help="Module name, e.g. Port, Dio, Mcu")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_MCU_DIR / "rm0090.pdf")
    parser.add_argument("--rm-pages", default="268-286", help="Page range in rm0090.pdf")
    parser.add_argument("--svd", type=Path, default=DOCS_MCU_DIR / "STM32F407.svd")
    args = parser.parse_args()

    api_key, model = load_settings()
    runner = GeminiRunner(api_key=api_key, primary_model=model, system_prompt=load_system_prompt())

    mod_state = module_state_dir(args.module)
    spec_ctx = collect_specs_compact(args.module, mod_state)

    rm_ctx = "[MISSING_IN_CONTEXT: rm0090.pdf not found]"
    if args.rm_pdf.exists():
        s, e = parse_range(args.rm_pages)
        print(f"[SADAgent] Reading RM0090 pages {s}-{e}...")
        rm_ctx = extract_pdf_text(args.rm_pdf, s, e, max_chars=35_000)

    svd_ctx = read_text(args.svd)[:35_000]
    context = f"{spec_ctx}\n\n## RM0090 EXCERPT\n{rm_ctx}\n\n## SVD EXCERPT\n{svd_ctx}"

    print(f"[SADAgent] Designing ASPICE SWE.2 SAD for {args.module}...")
    prompt = render(load_prompt("00_sad_designer.md"), {
        "MODULE_NAME": args.module,
        "CONTEXT_DATA": context,
    })
    result = runner.generate(prompt)

    design_dir = REPO_ROOT / "docs" / "system-analysis-design" / args.module.lower()
    design_dir.mkdir(parents=True, exist_ok=True)
    out_sad = design_dir / f"{args.module.lower()}_SAD_R25_11.md"
    out_sad.write_text(result, encoding="utf-8")
    print(f"[SADAgent] DONE -> {out_sad}")


if __name__ == "__main__":
    main()
