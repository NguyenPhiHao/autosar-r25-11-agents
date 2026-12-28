from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv

AGENTS_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = AGENTS_DIR.parent

ENV_FILE = REPO_ROOT / "env" / ".env"
PROMPTS_SYS_DIR = AGENTS_DIR / "prompts-sys"
PROMPTS_AGENTS_DIR = AGENTS_DIR / "prompts-agents"
PROMPTS_R25_DIR = AGENTS_DIR / "prompts-autosar-r25-11"
DOCS_AUTOSAR_DIR = REPO_ROOT / "docs" / "docs-autosar" / "autosar_r25_11"
DOCS_MCU_DIR = REPO_ROOT / "docs" / "docs-microcontrller"
STATE_DIR = AGENTS_DIR / "state"
AUTOSAR_OUT_DIR = REPO_ROOT / "autosar-r25-11"

DEFAULT_FALLBACK_MODELS = [
    "gemini-3.8-flash",
    "gemini-3.7-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-2.5-flash",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash-lite",
]


def load_settings() -> tuple[str, str]:
    load_dotenv(ENV_FILE)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model = os.getenv("GEMINI_MODEL", "gemini-3.7-flash").strip()
    if not api_key or api_key == "your_api_key_here":
        raise SystemExit(f"GEMINI_API_KEY is missing or placeholder in {ENV_FILE}")
    return api_key, model


def load_prompt(filename: str) -> str:
    path = PROMPTS_AGENTS_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing prompt file: {path}")
    return path.read_text(encoding="utf-8")


def load_system_prompt() -> str:
    sys_prompt = load_prompt("00_system_master.md")
    repo_tree = read_text(PROMPTS_SYS_DIR / "00_system_repo.md", "")
    if repo_tree:
        sys_prompt += "\n\n## REPOSITORY STRUCTURE (00_system_repo.md)\n```\n" + repo_tree + "\n```"
    return sys_prompt


def load_module_layer_prompt(module: str, layer: str) -> str:
    """Load 1-to-1 file prompts recursively under prompts-autosar-r25-11/autosar-<LAYER>/<module>/."""
    mod = module.lower()
    lyr = layer.upper()
    candidates = [
        PROMPTS_R25_DIR / f"autosar-{lyr}" / mod,
        PROMPTS_R25_DIR / f"autosar-{lyr}" / f"{mod}-autosar-{lyr}",
    ]
    parts: list[str] = []
    for base in candidates:
        if not base.is_dir():
            continue
        for md_file in sorted(base.rglob("*.md")):
            rel = md_file.relative_to(base).as_posix()
            parts.append(f"#### File Prompt: {rel}\n" + md_file.read_text(encoding="utf-8", errors="replace"))
    return "\n\n".join(parts)


def render(template: str, variables: dict[str, str]) -> str:
    out = template
    for k, v in variables.items():
        out = out.replace(f"{{{{{k}}}}}", v)
    return out


def read_text(path: Path | None, fallback: str = "[MISSING_IN_CONTEXT]") -> str:
    if path is None or not path.exists():
        return fallback
    return path.read_text(encoding="utf-8", errors="replace")


def parse_range(spec: str) -> tuple[int, int]:
    parts = spec.split("-", maxsplit=1)
    return (int(parts[0]), int(parts[1])) if len(parts) == 2 else (int(parts[0]), int(parts[0]))


def module_state_dir(module: str) -> Path:
    d = STATE_DIR / module.lower()
    d.mkdir(parents=True, exist_ok=True)
    return d
