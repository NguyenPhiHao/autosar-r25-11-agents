from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from config import DOCS_AUTOSAR_DIR, REPO_ROOT, load_prompt, load_settings, load_system_prompt, module_state_dir, parse_range, render
from llm_client import GeminiRunner
from pdf_chunker import extract_pdf_text

JSON_BLOCK_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)

SHEET_SPECS = [
    ("metadata", "01_Metadata", ["key", "value", "sws_id", "notes"]),
    ("srs_requirements", "02_SRS_Requirements", ["srs_id", "title", "category", "description", "mapped_sws_ids", "status"]),
    ("errors", "03_Errors_DET", ["error_name", "category", "hex_value", "sws_id", "trigger_condition"]),
    ("types", "04_Types", ["type_name", "kind", "definition", "valid_range", "sws_id"]),
    ("apis", "05_APIs", ["api_name", "service_id", "signature", "sync_async", "reentrancy", "config_switch", "det_check_order", "behavior", "sws_id"]),
    ("ecuc_config", "06_ECUC_Config", ["container", "parameter", "scope", "data_type", "default_value", "range", "sws_id"]),
    ("rtm", "07_RTM", ["req_id", "summary", "layer", "implemented_in", "verified_by", "status"]),
]

HEADER_FILL = PatternFill(start_color="1E3A5F", end_color="1E3A5F", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=10)
ALT_FILL = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")


def resolve_pdf(arg: Path | None) -> Path | None:
    if arg is None:
        return None
    if arg.exists():
        return arg
    for hit in DOCS_AUTOSAR_DIR.rglob(arg.name):
        if hit.is_file():
            return hit
    return None


def extract_json_payload(raw_text: str) -> dict:
    match = JSON_BLOCK_RE.search(raw_text)
    payload = match.group(1) if match else raw_text.strip()
    return json.loads(payload)


def write_styled_workbook(data: dict, out_path: Path) -> None:
    wb = Workbook()
    # Remove default blank sheet
    wb.remove(wb.active)

    for json_key, sheet_name, cols in SHEET_SPECS:
        ws = wb.create_sheet(title=sheet_name)
        ws.append([c.replace("_", " ").title() for c in cols])

        for col_idx in range(1, len(cols) + 1):
            cell = ws.cell(row=1, column=col_idx)
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        rows = data.get(json_key, [])
        if not isinstance(rows, list):
            rows = []

        for r_idx, item in enumerate(rows, start=2):
            if not isinstance(item, dict):
                continue
            ws.append([str(item.get(c, "")) for c in cols])
            for c_idx in range(1, len(cols) + 1):
                cell = ws.cell(row=r_idx, column=c_idx)
                cell.alignment = Alignment(vertical="top", wrap_text=True)
                if r_idx % 2 == 1:
                    cell.fill = ALT_FILL

        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{max(1, ws.max_row)}"

        for col_idx, col_name in enumerate(cols, start=1):
            max_len = len(col_name) + 4
            for r in range(2, min(ws.max_row + 1, 100)):
                val = str(ws.cell(row=r, column=col_idx).value or "")
                max_len = max(max_len, min(len(val), 52))
            ws.column_dimensions[get_column_letter(col_idx)].width = max(14, max_len + 2)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract AUTOSAR R25-11 SRS/SWS PDFs into a structured Excel workbook")
    parser.add_argument("--module", required=True, help="Module name, e.g. Port, Dio, Mcu")
    parser.add_argument("--sws-pdf", type=Path, help="SWS PDF name or path")
    parser.add_argument("--sws-pages", default="1-50", help="Page range for SWS PDF")
    parser.add_argument("--srs-pdf", type=Path, help="Optional SRS/RS PDF name or path")
    parser.add_argument("--srs-pages", default="1-40", help="Page range for SRS/RS PDF")
    args = parser.parse_args()

    api_key, model = load_settings()
    runner = GeminiRunner(api_key=api_key, primary_model=model, system_prompt=load_system_prompt())

    chunks: list[str] = []
    srs_path = resolve_pdf(args.srs_pdf)
    if srs_path:
        s, e = parse_range(args.srs_pages)
        print(f"[ExcelSpecAgent] Reading SRS {srs_path.name} (pages {s}-{e})...")
        chunks.append(f"## SRS DOCUMENT ({srs_path.name})\n" + extract_pdf_text(srs_path, s, e, max_chars=70_000))

    sws_path = resolve_pdf(args.sws_pdf)
    if sws_path:
        s, e = parse_range(args.sws_pages)
        print(f"[ExcelSpecAgent] Reading SWS {sws_path.name} (pages {s}-{e})...")
        chunks.append(f"## SWS DOCUMENT ({sws_path.name})\n" + extract_pdf_text(sws_path, s, e, max_chars=90_000))

    if not chunks:
        raise SystemExit("Provide at least --sws-pdf or --srs-pdf pointing to an existing PDF.")

    prompt = render(load_prompt("00_excel_spec_extractor.md"), {
        "MODULE_NAME": args.module,
        "CONTEXT_DATA": "\n\n".join(chunks),
    })
    print(f"[ExcelSpecAgent] Generating structured spec JSON for {args.module}...")
    raw = runner.generate(prompt)

    mod_state = module_state_dir(args.module)
    raw_file = mod_state / f"{args.module.lower()}_spec_raw.md"
    raw_file.write_text(raw, encoding="utf-8")

    data = extract_json_payload(raw)
    design_dir = REPO_ROOT / "docs" / "system-analysis-design" / args.module.lower()
    design_dir.mkdir(parents=True, exist_ok=True)
    out_xlsx = design_dir / f"{args.module.lower()}_SWS_R25_11.xlsx"
    write_styled_workbook(data, out_xlsx)
    print(f"[ExcelSpecAgent] DONE -> {out_xlsx}")
    print(f"[ExcelSpecAgent] You can now review/edit this Excel file before running codegen agents.")


if __name__ == "__main__":
    main()
