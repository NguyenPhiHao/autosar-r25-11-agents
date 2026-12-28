from __future__ import annotations

import re
from pathlib import Path

FILE_BLOCK_PATTERN = re.compile(
    r"^###\s*FILE:\s*([^\r\n]+)\r?\n```(?:c|h|cpp|cmake|txt)?\r?\n(.*?)\r?\n```",
    re.MULTILINE | re.DOTALL,
)


def parse_and_write_files(markdown_output: str, output_root: Path) -> list[Path]:
    """Extract '### FILE: <path>' code blocks and write them under output_root."""
    written: list[Path] = []
    for match in FILE_BLOCK_PATTERN.finditer(markdown_output):
        rel_path_str = match.group(1).strip().replace("\\", "/")
        code_content = match.group(2)

        # Prevent path traversal outside output_root
        rel_path = Path(rel_path_str)
        if rel_path.is_absolute() or ".." in rel_path.parts:
            print(f"[SKIP] Unsafe path ignored: {rel_path_str}")
            continue

        target = output_root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(code_content.rstrip() + "\n", encoding="utf-8")
        written.append(target)
        print(f"[WROTE] {target}")

    return written
