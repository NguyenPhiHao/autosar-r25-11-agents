from __future__ import annotations
import subprocess, sys
from pathlib import Path
_SRC_ROOT = str(Path(__file__).resolve().parent.parent)
if _SRC_ROOT not in sys.path:
    sys.path.insert(0, _SRC_ROOT)
from config import REPO_ROOT

AGENT_ID = "06"
AGENT_NAME = "Excel SSOT Builder"
AGENT_STAGE = "SWE.1"

def run(runner, module: str, sws_pdf=None, sws_pages="1-50", **kwargs) -> Path:
    script = Path(__file__).resolve().parent.parent / "excel_spec_agent.py"
    cmd = [sys.executable, str(script), "--module", module, "--sws-pages", sws_pages]
    if sws_pdf:
        cmd += ["--sws-pdf", str(sws_pdf)]
    subprocess.run(cmd, cwd=str(REPO_ROOT), check=True)
    return REPO_ROOT / "docs" / "system-analysis-design" / module.lower() / f"{module.lower()}_SWS_R25_11.xlsx"
