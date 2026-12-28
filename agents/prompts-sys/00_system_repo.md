F:\autosar-r25-11-agents\
├── .git\                         # Quản lý phiên bản Git (không động tới)
├── .gitignore                    # Bắt buộc ở gốc để Git nhận diện rule chặn
│
├── env\                          # Thư mục riêng chứa cấu hình & môi trường
│   ├── .env                      # API key thật (bị .gitignore chặn)
│   ├── .env.example              # Mẫu cấu hình (được đẩy lên Git)
│   ├── requirements.txt          # Danh sách thư viện Python
│   └── .venv\                    # Môi trường ảo Python (bị .gitignore chặn)
│
├── UI\                           # Giao diện Web Studio điều khiển Multi-Agent
│   ├── web_ui.py                 # Local Web Server (http://127.0.0.1:8765)
│   └── launch_web_ui.bat         # Nhấp đúp để mở Web UI
│
├── docs\                         # Tài liệu chuẩn AUTOSAR & Vi điều khiển
│   ├── docs-autosar\
│   │   └── autosar_r25_11\
│   │       └── 04-MCAL\          # PDF AUTOSAR Classic R25-11 SWS
│   └── docs-microcontrller\
│       ├── rm0090.pdf
│       └── STM32F407.svd
│
├── agents\                       # Toàn bộ hệ thống AI Agents
│   ├── prompts-sys\
│   │   └── 00_system_repo.md
│   │
│   ├── prompts-agents\
│   │   ├── 00_system_master.md
│   │   ├── 01_spec_extractor.md
│   │   ├── 02_hw_architect.md
│   │   ├── 03_code_generator.md
│   │   ├── 04_code_reviewer.md
│   │   └── 05_test_and_trace.md
│   │
│   ├── src-agents\               # Hệ thống Multi-Agent tách module
│   │   ├── config.py             # Cấu hình đường dẫn & nạp prompt
│   │   ├── llm_client.py         # Gemini client (retry + fallback 7 model)
│   │   ├── spec_agent.py         # Agent 1: Đọc PDF AUTOSAR R25-11 SWS
│   │   ├── arch_agent.py         # Agent 2: Ánh xạ thanh ghi STM32F407VG
│   │   ├── code_agent_base.py    # Core sinh mã nguồn theo từng tầng
│   │   ├── code_hld_agent.py     # Agent 3a: Sinh HLD-MCAL
│   │   ├── code_ipc_agent.py     # Agent 3b: Sinh IPC_MCAL
│   │   ├── code_ip_agent.py      # Agent 3c: Sinh IP_MCAL
│   │   ├── code_cfg_agent.py     # Agent 3d: Sinh Config
│   │   ├── review_agent.py       # Agent 4: Review AUTOSAR/MISRA/Build
│   │   ├── test_agent.py         # Agent 5: Unit Test & RTM
│   │   ├── orchestrator.py       # CLI điều phối chung
│   │   ├── tree_builder.py       # Tự tạo cây thư mục từ 00_system_repo.md
│   │   ├── pdf_chunker.py        # Trích xuất PDF theo trang
│   │   └── file_parser.py        # Ghi file từ khối ### FILE:
│   │
│   ├── prompts-autosar-r25-11\   # Prompt 1-1 theo từng file mã nguồn (inc/ & src/)
│   │   ├── autosar-HLD\
│   │   │   ├── port\
│   │   │   │   ├── inc\
│   │   │   │   └── src\
│   │   │   └── dio\
│   │   │       ├── inc\
│   │   │       └── src\
│   │   ├── autosar-IPC\
│   │   │   ├── port\
│   │   │   │   ├── inc\
│   │   │   │   └── src\
│   │   │   └── dio\
│   │   │       ├── inc\
│   │   │       └── src\
│   │   └── autosar-IP\
│   │       ├── port\
│   │       │   ├── inc\
│   │       │   └── src\
│   │       └── dio\
│   │           ├── inc\
│   │           └── src\
│   │
│   └── state\                    # Lưu Spec Sheet, Arch, Review, RTM theo module
│       ├── .gitkeep
│       ├── port\
│       └── dio\
│
└── autosar-r25-11\               # Toàn bộ mã nguồn C/H AUTOSAR R25-11 (sinh tự động)
    ├── .gitkeep
    └── STM32F407VG\
        ├── MCAL\                 # Kiến trúc MCAL 3 tầng thống nhất
        │   ├── HLD-MCAL\
        │   │   ├── Port\
        │   │   │   ├── inc\
        │   │   │   └── src\
        │   │   └── Dio\
        │   │       ├── inc\
        │   │       └── src\
        │   ├── IPC_MCAL\
        │   │   ├── Port\
        │   │   │   ├── inc\
        │   │   │   └── src\
        │   │   └── Dio\
        │   │       ├── inc\
        │   │       └── src\
        │   └── IP_MCAL\
        │       ├── Port\
        │       │   ├── inc\
        │       │   └── src\
        │       └── Dio\
        │           ├── inc\
        │           └── src\
        ├── Config\
        │   ├── Port\
        │   │   ├── inc\
        │   │   └── src\
        │   └── Dio\
        │       ├── inc\
        │       └── src\
        ├── Common\
        ├── BSW\
        ├── Platform\
        ├── App\
        ├── Tests\
        └── Build\
