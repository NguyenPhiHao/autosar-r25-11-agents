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
├── docs\                         # Tài liệu chuẩn AUTOSAR & Vi điều khiển
│   ├── docs-autosar\
│   │   └── autosar_r25_11\
│   │       └── 04-MCAL\          # Đặt PDF AUTOSAR Classic R25-11 SWS tại đây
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
│   ├── src-agents\
│   │   ├── orchestrator.py
│   │   ├── tree_builder.py
│   │   ├── pdf_chunker.py
│   │   └── file_parser.py
│   │
│   ├── prompts-autosar-r25-11\
│   │   ├── autosar-HLD\
│   │   │   ├── port-autosar-HLD\
│   │   │   └── dio-autosar-HLD\
│   │   ├── autosar-IPC\
│   │   │   ├── port-autosar-IPC\
│   │   │   └── dio-autosar-IPC\
│   │   └── autosar-IP\
│   │       ├── port-autosar-IP\
│   │       └── dio-autosar-IP\
│   │
│   └── state\
│       └── .gitkeep              # Lưu Spec Sheet, Arch, Review, RTM theo module
│
└── autosar-r25-11\               # Toàn bộ mã nguồn C/H AUTOSAR R25-11
    ├── .gitkeep
    └── STM32F407VG\              # Nơi chứa mã nguồn firmware STM32F407VG
