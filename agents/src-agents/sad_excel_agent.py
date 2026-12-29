from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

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

JSON_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)

SHEETS = [
    ("doc_control", "01_Doc_Control", ["field", "value", "notes"]),
    ("static_components", "02_Static_Components", ["component", "layer", "files", "responsibility", "isolation_rule"]),
    ("dynamic_states", "03_Dynamic_States", ["state", "entry_condition", "exit_condition", "allowed_apis", "error_behavior"]),
    ("interface_contracts", "04_Interface_Contracts", ["direction", "signature", "service_id", "reentrancy", "return_or_det", "critical_section"]),
    ("hw_resources", "05_HW_Resources", ["peripheral_reg", "base_address", "offset", "bitfields", "access", "rcc_or_nvic", "ram_flash_note"]),
    ("sws_traceability", "06_SWS_Traceability", ["sws_id", "sad_component", "layer", "function_name", "verify_stage"]),
]

HEADER_FILL = PatternFill(start_color="0F2B5B", end_color="0F2B5B", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=10)
ALT_FILL = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
THIN = Side(style="thin", color="CBD5E1")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def parse_json(raw: str) -> dict:
    m = JSON_RE.search(raw)
    return json.loads(m.group(1) if m else raw.strip())


def write_sad_workbook(data: dict, out_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    for key, title, cols in SHEETS:
        ws = wb.create_sheet(title=title)
        ws.append([c.replace("_", " ").title() for c in cols])
        for c_idx in range(1, len(cols) + 1):
            cell = ws.cell(row=1, column=c_idx)
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = BORDER
        ws.row_dimensions[1].height = 26

        rows = data.get(key, [])
        if not isinstance(rows, list):
            rows = []
        for r_idx, item in enumerate(rows, start=2):
            if not isinstance(item, dict):
                continue
            ws.append([str(item.get(c, "")) for c in cols])
            for c_idx in range(1, len(cols) + 1):
                cell = ws.cell(row=r_idx, column=c_idx)
                cell.border = BORDER
                cell.alignment = Alignment(vertical="top", wrap_text=True)
                if r_idx % 2 == 1:
                    cell.fill = ALT_FILL

        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{max(1, ws.max_row)}"
        for c_idx, col_name in enumerate(cols, start=1):
            width = max(16, min(52, max(len(col_name) + 6, *(len(str(ws.cell(row=r, column=c_idx).value or "")) for r in range(1, min(ws.max_row + 1, 80))))))
            ws.column_dimensions[get_column_letter(c_idx)].width = width

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate ASPICE SWE.2 SAD Excel Workbook")
    parser.add_argument("--module", required=True, help="Module name, e.g. Port, Dio, Mcu")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_MCU_DIR / "rm0090.pdf")
    parser.add_argument("--rm-pages", default="268-286")
    parser.add_argument("--svd", type=Path, default=DOCS_MCU_DIR / "STM32F407.svd")
    args = parser.parse_args()

    api_key, model = load_settings()
    runner = GeminiRunner(api_key=api_key, primary_model=model, system_prompt=load_system_prompt())

    mod_state = module_state_dir(args.module)
    spec_ctx = collect_specs_compact(args.module, mod_state)

    rm_ctx = "[MISSING_IN_CONTEXT: rm0090.pdf]"
    if args.rm_pdf.exists():
        s, e = parse_range(args.rm_pages)
        print(f"[SADExcelAgent] Reading RM0090 pages {s}-{e}...")
        rm_ctx = extract_pdf_text(args.rm_pdf, s, e, max_chars=30_000)

    svd_ctx = read_text(args.svd)[:30_000]
    context = f"{spec_ctx}\n\n## RM0090 EXCERPT\n{rm_ctx}\n\n## SVD EXCERPT\n{svd_ctx}"

    print(f"[SADExcelAgent] Generating SWE.2 SAD Excel JSON for {args.module}...")
    raw = runner.generate(render(load_prompt("00_sad_excel.md"), {
        "MODULE_NAME": args.module,
        "CONTEXT_DATA": context,
    }))

    raw_out = mod_state / f"{args.module.lower()}_sad_raw.md"
    raw_out.write_text(raw, encoding="utf-8")

    out_xlsx = REPO_ROOT / "docs" / "system-analysis-design" / args.module.lower() / f"{args.module.lower()}_SAD_R25_11.xlsx"
    write_sad_workbook(parse_json(raw), out_xlsx)
    print(f"[SADExcelAgent] DONE -> {out_xlsx}")


if __name__ == "__main__":
    main()
