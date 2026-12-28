# Stage 0: Module Database Preparation (`db_builder_agent.py`)

Mục tiêu: Chuẩn bị cơ sở dữ liệu gọn nhẹ cho từng module **bằng Python thuần (0 token LLM)** trước khi chạy `SWE.1` → `SWE.6`, giúp giảm **6–10× lượng token đầu vào** và hạn chế tối đa lỗi `HTTP 429 / 503`.

## Đầu ra tại `docs/database/<module>/`
- `module_db_summary.json`: Danh mục nguồn dữ liệu, kích thước, ước lượng token.
- `svd_registers.json`: Chỉ trích đúng peripheral(s) của module từ `STM32F407.svd` (Base Address, Offset, Reset Value, Access, Bitfields).
- `rm0090_slice.txt`: Văn bản sạch đúng khoảng trang `rm0090.pdf` của module.
- `sws_text.txt` + `sws_toc.json`: Văn bản trích từ `AUTOSAR_CP_SWS_<Module>*.pdf` kèm chỉ mục trang.
