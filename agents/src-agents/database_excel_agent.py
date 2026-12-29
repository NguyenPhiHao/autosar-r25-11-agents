from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from config import DOCS_AUTOSAR_DIR, REPO_ROOT, load_settings, load_system_prompt, parse_range, render
from llm_client import GeminiRunner
from pdf_chunker import extract_pdf_text

JSON_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)
PROMPT_PATH = REPO_ROOT / "agents" / "prompts-excel" / "00_database_autosar_excel.md"
OUT_ROOT_DIR = REPO_ROOT / "docs" / "database_autosar"
CACHE_DB_DIR = REPO_ROOT / "docs" / "database"

HEADERS = [
    ("stt", "STT", 7),
    ("sws_id", "ID SWS", 20),
    ("srs_id", "ID SRS", 16),
    ("chapter", "Chương / Mục", 14),
    ("req_type", "Loại yêu cầu", 16),
    ("content", "Nội dung", 52),
    ("layer", "Tầng (Layer)", 14),
    ("file_impl", "File triển khai", 38),
    ("symbol", "Hàm / Macro", 26),
    ("priority", "Mức ưu tiên", 16),
    ("test_case", "Test Case", 20),
    ("status", "Trạng thái", 13),
]

NAVY = PatternFill(start_color="0F2B5B", end_color="0F2B5B", fill_type="solid")
ALT = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
THIN = Side(style="thin", color="CBD5E1")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def find_sws_pdf(module: str, explicit: Path | None) -> Path | None:
    if explicit and explicit.exists():
        return explicit
    if DOCS_AUTOSAR_DIR.exists():
        if explicit:
            for p in DOCS_AUTOSAR_DIR.rglob(explicit.name):
                if p.is_file():
                    return p
        for p in sorted(DOCS_AUTOSAR_DIR.rglob("AUTOSAR_CP_SWS_*.pdf")):
            if module.lower() in p.name.lower():
                return p
    return None


def parse_json(raw: str) -> dict:
    m = JSON_RE.search(raw)
    return json.loads(m.group(1) if m else raw.strip())


def write_database_xlsx(rows: list[dict], out_path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "01_SWS_Database"

    ws.append([h[1] for h in HEADERS])
    for c_idx, (_, _, w) in enumerate(HEADERS, start=1):
        cell = ws.cell(row=1, column=c_idx)
        cell.fill = NAVY
        cell.font = Font(color="FFFFFF", bold=True, size=10)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
        ws.column_dimensions[get_column_letter(c_idx)].width = w
    ws.row_dimensions[1].height = 28

    for idx, item in enumerate(rows, start=1):
        if not isinstance(item, dict):
            continue
        vals = [idx] + [str(item.get(key, "")) for key, _, _ in HEADERS[1:]]
        ws.append(vals)
        r = idx + 1
        for c_idx in range(1, len(HEADERS) + 1):
            cell = ws.cell(row=r, column=c_idx)
            cell.border = BORDER
            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True,
                horizontal="center" if c_idx in (1, 4, 7, 10, 12) else "left",
            )
            if r % 2 == 1:
                cell.fill = ALT

    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(HEADERS))}{max(1, ws.max_row)}"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build docs/database_autosar/<module>/database_<module>_autosar.xlsx")
    parser.add_argument("--module", required=True, help="Module name, e.g. Port, Dio, Spi")
    parser.add_argument("--sws-pdf", type=Path, help="Optional SWS PDF name or path")
    parser.add_argument("--sws-pages", default="1-25", help="Page range if reading PDF directly")
    args = parser.parse_args()

    mod = args.module
    ml = mod.lower()

    cached_sws = CACHE_DB_DIR / ml / "sws_text.txt"
    if cached_sws.exists():
        print(f"[DBExcelAgent] Reusing cached {cached_sws}...")
        sws_text = cached_sws.read_text(encoding="utf-8", errors="replace")[:70_000]
    else:
        pdf = find_sws_pdf(mod, args.sws_pdf)
        if not pdf:
            raise SystemExit(f"Cannot find SWS PDF for '{mod}' under {DOCS_AUTOSAR_DIR}")
        s, e = parse_range(args.sws_pages)
        print(f"[DBExcelAgent] Extracting {pdf.name} (pages {s}-{e})...")
        sws_text = extract_pdf_text(pdf, s, e, max_chars=70_000)

    api_key, model = load_settings()
    runner = GeminiRunner(api_key=api_key, primary_model=model, system_prompt=load_system_prompt())
    prompt = render(PROMPT_PATH.read_text(encoding="utf-8"), {
        "MODULE_NAME": mod,
        "CONTEXT_DATA": sws_text,
    })

    print(f"[DBExcelAgent] Generating database_{ml}_autosar.xlsx ...")
    raw = runner.generate(prompt)
    data = parse_json(raw)
    rows = data.get("rows", [])

    out_xlsx = OUT_ROOT_DIR / ml / f"database_{ml}_autosar.xlsx"
    write_database_xlsx(rows, out_xlsx)
    print(f"[DBExcelAgent] DONE -> {out_xlsx} ({len(rows)} SWS rows)")


if __name__ == "__main__":
    main()
