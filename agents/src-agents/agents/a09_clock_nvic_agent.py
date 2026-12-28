from __future__ import annotations
import sys
from pathlib import Path

_SRC_ROOT = str(Path(__file__).resolve().parent.parent)
if _SRC_ROOT not in sys.path:
    sys.path.insert(0, _SRC_ROOT)

from agent_runtime import execute_agent, run_standalone_cli
from llm_client import GeminiRunner

AGENT_ID = "09"
AGENT_NAME = "Clock, PinMux & NVIC"
AGENT_STAGE = "SWE.2"
PROMPT_FILE = "09_clock_nvic.md"
OUTPUT_FILE = "09_clock_nvic.md"
CTX_TYPE = "hw_arch"
WRITES_CODE = False


def run(runner: GeminiRunner, module: str, **kwargs) -> Path:
    return execute_agent(
        runner,
        agent_id=AGENT_ID,
        agent_name=AGENT_NAME,
        prompt_file=PROMPT_FILE,
        output_file=OUTPUT_FILE,
        ctx_type=CTX_TYPE,
        writes_code=WRITES_CODE,
        module=module,
        **kwargs,
    )


if __name__ == "__main__":
    run_standalone_cli(run, AGENT_ID, AGENT_NAME)
