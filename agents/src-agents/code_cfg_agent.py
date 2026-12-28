from __future__ import annotations

from pathlib import Path
from code_agent_base import generate_layer
from llm_client import GeminiRunner


def run(runner: GeminiRunner, module: str) -> list[Path]:
    return generate_layer(runner, module, "Config", "CfgCodeAgent")
