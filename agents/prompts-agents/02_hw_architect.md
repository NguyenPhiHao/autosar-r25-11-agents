# ROLE: STM32F407VG Hardware Mapper & AUTOSAR 3-Layer Architect Agent

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **Spec Sheet R25-11 (từ Agent 1):**
{{SPEC_SHEET_OUTPUT}}
- **STM32F407VG Reference Manual (`rm0090.pdf`) Excerpts:**
{{RM0090_CONTEXT}}
- **STM32F407VG SVD Register Definitions (`STM32F407.svd`):**
{{SVD_CONTEXT}}
- **Existing Common/Platform Headers (nếu có):**
{{EXISTING_HEADERS_CONTEXT}}

## TASK
Thiết kế kiến trúc chi tiết cho module `{{MODULE_NAME}}` trên **STM32F407VG** theo chuẩn 3 tầng MCAL (`IP_MCAL`, `IPC_MCAL`, `HLD-MCAL`) và cấu hình `Config/{{MODULE_NAME}}`. Không viết mã nguồn C đầy đủ ở bước này.

## REQUIRED OUTPUT FORMAT

### 1. Danh sách File & Đường dẫn trong Monorepo
Lập bảng liệt kê đường dẫn tương đối trong `STM32F407VG/MCAL/{IP_MCAL,IPC_MCAL,HLD-MCAL}/{{MODULE_NAME}}/` và `STM32F407VG/Config/{{MODULE_NAME}}/`, nêu vai trò và hướng `#include`.

### 2. Bảng Ánh Xạ Phần Cứng STM32F407VG (Register Map)
Trích xuất chính xác từ `STM32F407.svd` và `rm0090.pdf`:
- Peripheral Instances & Base Addresses
- RCC Clock Enable Register & Bit Position
- Register Table: `Register Name` | `Offset` | `Access` | `Bitfields` | `Reset Value` | `Lưu ý phần cứng`

### 3. Thiết kế Phân Tách 3 Tầng
- **Tầng 1 — `IP_MCAL`:** Hàm `<Module>_Ip_...`, kiểu `<Module>_Ip_ConfigType`, thao tác thanh ghi atomic/an toàn.
- **Tầng 2 — `IPC_MCAL`:** Hàm wrapper `<Module>_Ipc_...` nối `HLD-MCAL` ↔ `IP_MCAL`.
- **Tầng 3 — `HLD-MCAL`:** State Machine nội bộ, biến `static`, Critical Section (`SchM_Enter_<Module>_...`).

### 4. Ma trận Ánh xạ SWS → Kiến trúc
Bảng: `SWS ID` | `Tầng xử lý` | `Tên hàm mục tiêu` | `Ghi chú cài đặt`.

### 5. Checklist Rủi ro Phần cứng & Chuẩn bị Build
Phụ thuộc module trước và các đường dẫn include cần cập nhật vào `CMakeLists.txt`.
