from __future__ import annotations

from pathlib import Path
from pypdf import PdfReader


def extract_pdf_text(
    pdf_path: Path,
    start_page: int = 1,
    end_page: int | None = None,
    max_chars: int = 120_000,
) -> str:
    """Extract text from a 1-based inclusive page range of a PDF file."""
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    reader = PdfReader(str(pdf_path))
    total_pages = len(reader.pages)
    first = max(1, start_page)
    last = min(total_pages, end_page if end_page is not None else total_pages)

    chunks: list[str] = []
    current_len = 0
    for page_num in range(first, last + 1):
        text = reader.pages[page_num - 1].extract_text() or ""
        header = f"\n--- [PAGE {page_num}/{total_pages}] ---\n"
        block = header + text
        if current_len + len(block) > max_chars:
            chunks.append(
                f"\n[TRUNCATED AT PAGE {page_num - 1}: reached max_chars={max_chars}]\n"
            )
            break
        chunks.append(block)
        current_len += len(block)

    return "".join(chunks)


def search_pdf_pages(pdf_path: Path, keyword: str, limit: int = 20) -> list[int]:
    """Return 1-based page numbers matching a keyword (case-insensitive)."""
    if not pdf_path.exists():
        return []
    reader = PdfReader(str(pdf_path))
    needle = keyword.lower()
    hits: list[int] = []
    for idx, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").lower()
        if needle in text:
            hits.append(idx)
            if len(hits) >= limit:
                break
    return hits
