from __future__ import annotations

import argparse
from pathlib import Path

import arch_agent
import code_cfg_agent
import code_hld_agent
import code_ip_agent
import code_ipc_agent
import review_agent
import spec_agent
import test_agent
from config import DOCS_MCU_DIR, load_settings, load_system_prompt
from llm_client import GeminiRunner


def main() -> None:
    api_key, model = load_settings()

    parser = argparse.ArgumentParser(description="AUTOSAR R25-11 Modular Multi-Agent Orchestrator")
    parser.add_argument("--module", required=True, help="Module name, e.g. Port, Dio, Mcu")
    parser.add_argument(
        "--step",
        choices=["1", "2", "3", "4", "5", "all"],
        default="1",
        help="1=SpecAgent, 2=ArchAgent, 3=CodeAgents, 4=ReviewAgent, 5=TestAgent, all=1->5",
    )
    parser.add_argument("--sws-pdf", type=Path, help="SWS PDF name or path")
    parser.add_argument("--sws-pages", default="1-50", help="Page range for SWS PDF")
    parser.add_argument("--rm-pdf", type=Path, default=DOCS_MCU_DIR / "rm0090.pdf")
    parser.add_argument("--rm-pages", default="1-10", help="Page range for rm0090.pdf")
    parser.add_argument("--svd", type=Path, default=DOCS_MCU_DIR / "STM32F407.svd")
    parser.add_argument(
        "--layer",
        default="ALL",
        help="HLD | IPC | IP | Config | ALL (for step 3)",
    )
    parser.add_argument("--build-log", type=Path, help="Optional compiler log for step 4")
    args = parser.parse_args()

    runner = GeminiRunner(api_key=api_key, primary_model=model, system_prompt=load_system_prompt())
    steps = ["1", "2", "3", "4", "5"] if args.step == "all" else [args.step]

    if "1" in steps:
        spec_agent.run(runner, args.module, args.sws_pdf, args.sws_pages)
    if "2" in steps:
        arch_agent.run(runner, args.module, args.rm_pdf, args.rm_pages, args.svd)
    if "3" in steps:
        lyr = args.layer.upper()
        if lyr in ("HLD", "HLD-MCAL", "ALL"):
            code_hld_agent.run(runner, args.module)
        if lyr in ("IPC", "IPC_MCAL", "ALL"):
            code_ipc_agent.run(runner, args.module)
        if lyr in ("IP", "IP_MCAL", "ALL"):
            code_ip_agent.run(runner, args.module)
        if lyr in ("CONFIG", "CFG", "ALL"):
            code_cfg_agent.run(runner, args.module)
    if "4" in steps:
        review_agent.run(runner, args.module, args.build_log)
    if "5" in steps:
        test_agent.run(runner, args.module)


if __name__ == "__main__":
    main()
