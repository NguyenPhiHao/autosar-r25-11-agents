F:\autosar-r25-11-agents\
├── .git\
├── .gitignore
├── README.md
├── reorganize_repo.bat               # Script dọn thư mục cũ/trùng lặp an toàn (CMD)
├── env\                              # .env, .env.example, requirements.txt, .venv\
├── UI\                               # Web UI — Studio v6.2 Light (web_ui.py, launch_web_ui.bat)
├── docs\
│   ├── docs-autosar\
│   │   └── autosar_r25_11\
│   │       └── 04-MCAL\              # [INPUT] AUTOSAR_CP_SWS_*.pdf
│   ├── docs-microcontrller\          # [INPUT] rm0090.pdf, STM32F407.svd
│   ├── database_autosar\             # [OUTPUT] database_<module>_autosar.xlsx (01_SWS_Database)
│   └── system-analysis-design\       # [OUTPUT] <module>_SWS_R25_11.xlsx, <module>_SAD_R25_11.xlsx/.md
├── agents\
│   ├── prompts-sys\                  # 00_system_repo.md & 01_agents_catalog_r25_11.xlsx
│   ├── prompts-agents\               # System master + 26 prompt V-Model (01..26) + DB/SAD prompts
│   ├── prompts-excel\                # 6 prompt Excel chuẩn SWE.1..SWE.6 + 00_database_autosar_excel.md
│   ├── prompts-autosar-r25-11\       # Prompt 1-1 theo file C/H cho 15 module MCAL
│   │   ├── autosar-HLD\              # <module>/{inc,src}/
│   │   ├── autosar-IPC\              # <module>/{inc,src}/
│   │   └── autosar-IP\               # <module>/{inc,src}/
│   ├── src-agents\                   # Core runtime, orchestrator, Excel/DB builders
│   │   └── agents\                   # a01_*.py -> a26_*.py (SWE.1 -> SWE.6)
│   └── state\                        # Output Markdown trung gian theo module (01..26)
└── autosar-r25-11\
    └── STM32F407VG\                  # [OUTPUT] Firmware AUTOSAR R25-11 (25U, 11U, 0U)
        ├── MCAL\
        │   ├── HLD-MCAL\             # <Module>/{inc,src}/
        │   ├── IPC_MCAL\             # <Module>/{inc,src}/
        │   └── IP_MCAL\              # <Module>/{inc,src}/
        ├── Config\                   # <Module>/{inc,src}/
        ├── Common\
        ├── BSW\
        ├── Platform\
        ├── App\
        ├── Tests\
        └── Build\
