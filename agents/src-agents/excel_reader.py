from __future__ import annotations

from pathlib import Path
from openpyxl import load_workbook

from config import REPO_ROOT

SYSTEM_DESIGN_DIR = REPO_ROOT / "docs" / "system-analysis-design"


def find_module_excel(module: str) -> Path | None:
    """Locate docs/system-analysis-design/<module>/<module>_SWS_R25_11.xlsx."""
    mod = module.lower()
    candidates = [
        SYSTEM_DESIGN_DIR / mod / f"{mod}_SWS_R25_11.xlsx",
        SYSTEM_DESIGN_DIR / mod / f"{mod}_spec_r25_11.xlsx",
    ]
    for p in candidates:
        if p.exists():
            return p
    return None


def workbook_to_markdown(xlsx_path: Path, max_rows_per_sheet: int = 200) -> str:
    """Read an approved AUTOSAR spec workbook (.xlsx) into concise Markdown tables."""
    if not xlsx_path.exists():
        return f"[MISSING_IN_CONTEXT: Excel spec not found: {xlsx_path}]"

    wb = load_workbook(xlsx_path, data_only=True)
    sections: list[str] = [f"# APPROVED EXCEL SPEC: {xlsx_path.name}"]

    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        headers = [str(h or "").strip() for h in rows[0]]
        if not any(headers):
            continue

        lines = [
            f"\n## Sheet: {sheet_name}",
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
        ]
        for row in rows[1 : max_rows_per_sheet + 1]:
            vals = [str(v).replace("\n", " ").replace("|", "/").strip() if v is not None else "" for v in row]
            if not any(vals):
                continue
            lines.append("| " + " | ".join(vals) + " |")
        sections.append("\n".join(lines))

    return "\n".join(sections)
