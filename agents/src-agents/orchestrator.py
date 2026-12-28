from __future__ import annotations

import argparse
from pathlib import Path

from config import DOCS_MCU_DIR, load_settings, load_system_prompt
from llm_client import GeminiRunner
from registry import AGENT_REGISTRY, list_agents

STAGE_MAP = {
    "SWE.1": ["01", "02", "03", "04", "05", "06"],
    "SWE.2": ["07", "08", "09", "10"],
    "SWE.3": ["11", "12", "13", "14", "15"],
    "SWE.4": ["16", "17", "18", "19", "20", "21"],
    "SWE.5": ["22", "23"],
    "SWE.6": ["24", "25", "26"],
    "ALL": [f"{i:02d}" for i in range(1, 27)],
}


def main() -> None:
    parser = argparse.ArgumentParser(description="AUTOSAR R25-11 V-Model 26-Agent Orchestrator")
    parser.add_argument("--list-agents", action="store_true")
    parser.add_argument("--module", help="Module name, e.g. Port, Dio, Mcu")
    parser.add_argument("--agent", help="Single or comma-separated IDs, e.g. 10 or 12,13,14")
    parser.add_argument("--stage", choices=list(STAGE_MAP.keys()), help="Run a whole V-Model stage")
    parser.add_argument("--sws-pdf", type=Path)
    parser.add_argument("--sws-pages", default="1-50")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_MCU_DIR / "rm0090.pdf")
    parser.add_argument("--rm-pages", default="268-286")
    parser.add_argument("--svd", type=Path, default=DOCS_MCU_DIR / "STM32F407.svd")
    parser.add_argument("--build-log", type=Path)
    args = parser.parse_args()

    if args.list_agents:
        for aid, name, stage in list_agents():
            print(f"V{aid} | {stage:<6} | {name}")
        return

    if not args.module:
        raise SystemExit("--module is required.")

    if args.agent:
        targets = [x.strip().zfill(2) for x in args.agent.split(",") if x.strip()]
    elif args.stage:
        targets = STAGE_MAP[args.stage]
    else:
        targets = ["06"]

    api_key, model = load_settings()
    runner = GeminiRunner(api_key=api_key, primary_model=model, system_prompt=load_system_prompt())

    for aid in targets:
        mod = AGENT_REGISTRY.get(aid)
        if not mod:
            raise SystemExit(f"Unknown agent ID: {aid}. Run --list-agents.")
        mod.run(
            runner,
            args.module,
            sws_pdf=args.sws_pdf,
            sws_pages=args.sws_pages,
            rm_pdf=args.rm_pdf,
            rm_pages=args.rm_pages,
            svd_path=args.svd,
            build_log=args.build_log,
        )


if __name__ == "__main__":
    main()
