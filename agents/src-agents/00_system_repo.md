F:\autosar-r25-11-agents\
├── .git\                         # Quản lý phiên bản Git (không động tới)
├── .gitignore                    # Bắt buộc ở gốc để Git nhận diện rule chặn
├── launch_web_ui.bat             # Khởi chạy Web UI bằng 1 click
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
│   ├── src-agents\
│   │   ├── orchestrator.py
│   │   ├── web_ui.py
│   │   ├── tree_builder.py
│   │   ├── pdf_chunker.py
│   │   └── file_parser.py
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
        ├── MCAL\                 # Kiến trúc MCAL 3 tầng thống nhất (KHÔNG dùng 00_MCAL-HLD)
        │   ├── HLD-MCAL\         # Tầng High-Level Driver (Public AUTOSAR R25-11 API)
        │   │   ├── Port\
        │   │   │   ├── inc\      # Port.h, Port_Types.h, Port_VersionInfo.h
        │   │   │   └── src\      # Port.c
        │   │   └── Dio\
        │   │       ├── inc\      # Dio.h, Dio_Types.h, Dio_VersionInfo.h
        │   │       └── src\      # Dio.c
        │   ├── IPC_MCAL\         # Tầng Wrapper nối HLD-MCAL <-> IP_MCAL
        │   │   ├── Port\
        │   │   │   ├── inc\      # Port_Ipc.h, Port_Ipc_Types.h
        │   │   │   └── src\      # Port_Ipc.c
        │   │   └── Dio\
        │   │       ├── inc\      # Dio_Ipc.h, Dio_Ipc_Types.h
        │   │       └── src\      # Dio_Ipc.c
        │   └── IP_MCAL\          # Tầng phần cứng thuần túy STM32F407VG
        │       ├── Port\
        │       │   ├── inc\      # Port_Gpio_Ip.h, Port_Gpio_Ip_Types.h, Port_Gpio_Ip_VersionInfo.h, Port_Gpio_Ip_Devassert.h, Port_Hw.h
        │       │   └── src\      # Port_Gpio_Ip.c, Port_Hw.c
        │       └── Dio\
        │           ├── inc\      # Dio_Gpio_Ip.h, Dio_Gpio_Ip_Types.h, Dio_Gpio_Ip_VersionInfo.h, Dio_Gpio_Ip_Devassert.h
        │           └── src\      # Dio_Gpio_Ip.c
        ├── Config\               # File cấu hình Pre-Compile / Link-Time / Post-Build
        │   ├── Port\
        │   │   ├── inc\          # Port_Cfg.h
        │   │   └── src\          # Port_Cfg.c, Port_Lcfg.c, Port_PBcfg.c
        │   └── Dio\
        │       ├── inc\          # Dio_Cfg.h
        │       └── src\          # Dio_Cfg.c, Dio_Lcfg.c, Dio_PBcfg.c
        ├── Common\               # Std_Types.h, Platform_Types.h, STM32F4.h
        ├── BSW\                  # MemMap, Det, Dem, SchM stubs
        ├── Platform\             # Linker script & Startup ASM
        ├── App\                  # Ứng dụng / Smoke Test
        ├── Tests\                # Unit Test & RTM sinh bởi Agent 5
        └── Build\                # CMake / Ninja build output