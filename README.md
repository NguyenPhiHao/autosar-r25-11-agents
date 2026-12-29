# AUTOSAR Classic R25-11 AI Agents (STM32F407VG)

Hệ thống **26 AI Agents** theo chuẩn quy trình **ASPICE V-Model (`SWE.1` → `SWE.6`)** đọc tài liệu **AUTOSAR Classic R25-11** (`25.11.0`) và **STM32F407VG** (`rm0090.pdf`, `STM32F407.svd`), xuất **Excel Database / SAD** làm Single Source of Truth và sinh mã nguồn **MCAL 3 tầng** (`HLD-MCAL` / `IPC_MCAL` / `IP_MCAL` + `Config`).

## Cấu trúc thư mục chuẩn

```text
F:\autosar-r25-11-agents\
├── env\                       # .env (secret), .env.example, requirements.txt, .venv\
├── UI\                        # V-Model Studio v6.2 (web_ui.py, launch_web_ui.bat)
├── docs\
│   ├── docs-autosar\          # [INPUT] AUTOSAR_CP_SWS_*.pdf (04-MCAL\)
│   ├── docs-microcontrller\   # [INPUT] rm0090.pdf, STM32F407.svd
│   ├── database\              # [CACHE - gitignored] Cache 0 token theo module
│   ├── database_autosar\      # [OUTPUT] database_<module>_autosar.xlsx (01_SWS_Database)
│   └── system-analysis-design\# [OUTPUT] <module>_SWS_R25_11.xlsx & <module>_SAD_R25_11.xlsx/.md
├── agents\
│   ├── prompts-sys\           # 00_system_repo.md & 01_agents_catalog_r25_11.xlsx
│   ├── prompts-agents\        # System master + 26 prompt V-Model (01..26) + DB/SAD
│   ├── prompts-excel\         # 6 prompt Excel chuẩn SWE.1..SWE.6 + DB Excel
│   ├── prompts-autosar-r25-11\# Prompt 1-1 theo file C/H (15 module MCAL)
│   ├── src-agents\            # Core runtime, orchestrator, Excel/DB builders & 26 agents\
│   └── state\                 # Output Markdown trung gian của từng Agent theo module
└── autosar-r25-11\
    └── STM32F407VG\           # [OUTPUT] MCAL/{HLD-MCAL,IPC_MCAL,IP_MCAL}, Config, Common, BSW, Platform, App, Tests, Build
```

## Khởi chạy nhanh (Windows CMD)

```bat
cd /d F:\autosar-r25-11-agents
env\.venv\Scripts\activate.bat
UI\launch_web_ui.bat
```

Mở trình duyệt tại `http://127.0.0.1:8765` (Studio v6.2 Light Edition):
- Chọn **Module MCAL** ở cột trái.
- Chọn **V-Model Stage (`SWE.1`–`SWE.6`)** và dùng mũi tên **`‹` / `›`** (hoặc phím `←`/`→`) để chọn từng V-Task.
- Bấm **`▶ Chạy Vxx`** để chạy lẻ 1 Agent, **`▶ Chạy SWE này`** cho cả stage, hoặc **`⏩ Chạy tất cả SWE`** cho toàn bộ 26 Agent.

## Dọn thư mục cũ / trùng lặp

Chạy file **`reorganize_repo.bat`** tại thư mục gốc để tự động xoá các thư mục legacy trùng lặp (`agents\autosar-docs`, `STM32F407VG_R25-11`, `00_MCAL-HLD`, `port-autosar-*`, `dio-autosar-*`) mà **không** đụng tới PDF, file `.env` hay mã nguồn C/H đã sinh.
