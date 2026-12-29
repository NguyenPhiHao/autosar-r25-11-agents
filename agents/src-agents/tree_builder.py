from __future__ import annotations

import re
from pathlib import Path

# Reads ASCII tree from agents/prompts-sys/00_system_repo.md
# and creates every missing real directory inside REPO_ROOT without touching existing files.
# Automatically skips placeholder entries such as <module>, <Module>, {inc,src}, or gitignored cache dirs.

AGENTS_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = AGENTS_DIR.parent
DEFAULT_TREE_FILE = AGENTS_DIR / "prompts-sys" / "00_system_repo.md"

SKIP_NAMES = {".git", ".venv", ".gitignore", ".env", ".env.example", "requirements.txt"}
SKIP_REL_PATHS = {Path("docs/database")}
INVALID_CHARS_RE = re.compile(r'[<>{}*?"|:]')
ENTRY_RE = re.compile(r"^([│|\s]*)[├└]──\s*([^\s#]+)")


def parse_tree_directories(tree_text: str) -> list[Path]:
    """Parse real directory entries (ending with '/' or '\\') from an ASCII tree."""
    dirs: list[Path] = []
    stack: dict[int, str] = {}

    for raw_line in tree_text.splitlines():
        line = raw_line.replace("|", "│")
        match = ENTRY_RE.match(line)
        if not match:
            continue

        prefix, name = match.group(1), match.group(2)
        depth = len(prefix) // 4
        clean_name = name.rstrip("/\\")
        is_dir = name.endswith("/") or name.endswith("\\")

        # Clear deeper levels first so stale parents never leak
        for k in list(stack.keys()):
            if k >= depth:
                del stack[k]

        if clean_name in SKIP_NAMES:
            continue

        # Skip placeholder tokens like <module>, <Module>, {inc,src}, or invalid Windows chars
        if INVALID_CHARS_RE.search(clean_name):
            continue

        stack[depth] = clean_name

        if is_dir:
            parts = [stack[i] for i in sorted(stack.keys())]
            # Guard against nested entries missing a skipped parent
            if len(parts) != depth + 1:
                continue
            rel_path = Path(*parts)
            if rel_path in SKIP_REL_PATHS:
                continue
            if any(INVALID_CHARS_RE.search(p) for p in parts):
                continue
            dirs.append(rel_path)

    return dirs


def build_tree(tree_file: Path = DEFAULT_TREE_FILE) -> None:
    if not tree_file.exists():
        raise SystemExit(f"Tree definition not found: {tree_file}")

    text = tree_file.read_text(encoding="utf-8")
    dirs = parse_tree_directories(text)

    created = 0
    for rel_dir in dirs:
        target = REPO_ROOT / rel_dir
        if not target.exists():
            target.mkdir(parents=True, exist_ok=True)
            print(f"[MKDIR] {rel_dir}")
            created += 1

    print(f"Done. Checked {len(dirs)} directories from {tree_file.name}; created {created} new.")


if __name__ == "__main__":
    build_tree()
