from __future__ import annotations
import subprocess, sys
from pathlib import Path
_SRC_ROOT = str(Path(__file__).resolve().parent.parent)
if _SRC_ROOT not in sys.path:
    sys.path.insert(0, _SRC_ROOT)
from config import REPO_ROOT

AGENT_ID = "10"
AGENT_NAME = "SAD Architect (SWE.2)"
AGENT_STAGE = "SWE.2"

def run(runner, module: str, rm_pages="268-286", **kwargs) -> Path:
    script = Path(__file__).resolve().parent.parent / "sad_design_agent.py"
    cmd = [sys.executable, str(script), "--module", module, "--rm-pages", rm_pages]
    subprocess.run(cmd, cwd=str(REPO_ROOT), check=True)
    return REPO_ROOT / "docs" / "system-analysis-design" / module.lower() / f"{module.lower()}_SAD_R25_11.md"
