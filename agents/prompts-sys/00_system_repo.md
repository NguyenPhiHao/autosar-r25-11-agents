F:\autosar-r25-11-agents\
├── .git\
├── .gitignore
├── env\                          # .env, .env.example, requirements.txt, .venv\
├── UI\                           # V-Model Studio v3 (web_ui.py, launch_web_ui.bat)
├── docs\
│   ├── docs-autosar\autosar_r25_11\04-MCAL\
│   ├── docs-microcontrller\      # rm0090.pdf, STM32F407.svd
│   └── system-analysis-design\   # <mod>_SWS_R25_11.xlsx & <mod>_SAD_R25_11.md
├── agents\
│   ├── prompts-sys\              # 00_system_repo.md, 01_agents_catalog_r25_11.xlsx
│   ├── prompts-agents\           # 00_system_master.md + 26 prompts (01..26)
│   ├── src-agents\
│   │   ├── config.py, llm_client.py, agent_runtime.py, registry.py, orchestrator.py
│   │   ├── excel_spec_agent.py, excel_reader.py, sad_design_agent.py
│   │   ├── tree_builder.py, pdf_chunker.py, file_parser.py
│   │   └── agents\               # 26 V-Model Agents (SWE.1 -> SWE.6)
│   ├── prompts-autosar-r25-11\   # Prompt 1-1 theo file mã nguồn (inc/ & src/)
│   └── state\
└── autosar-r25-11\STM32F407VG\   # MCAL/{HLD-MCAL,IPC_MCAL,IP_MCAL}, Config, Tests, Build
