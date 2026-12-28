# Prompt sinh file: `Port_Gpio_Ip_Devassert.h` (IP-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/02_MCAL_IP/Port/include/Port_Gpio_Ip_Devassert.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Common.h"`

## 3. Macros & Constants chính
- `PORT_IP_DEVASSERT_VENDOR_ID` = `15`
- `PORT_IP_DEVASSERT_MODULE_ID` = `124`
- `PORT_IP_DEVASSERT_AR_RELEASE_MAJOR_VERSION` = `4`
- `PORT_IP_DEVASSERT_AR_RELEASE_MINOR_VERSION` = `4`
- `PORT_IP_DEVASSERT_AR_RELEASE_REVISION_VERSION` = `0`
- `PORT_IP_DEVASSERT_SW_MAJOR_VERSION` = `0`
- `PORT_IP_DEVASSERT_SW_MINOR_VERSION` = `9`
- `PORT_IP_DEVASSERT_SW_PATCH_VERSION` = `0`
- `BREAKPOINT_INSTR` = `"HLT #0"`
- `BREAKPOINT_INSTR` = `"BKPT #0"`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- (Không có)

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Nâng cấp macro `PORT_IP_DEVASSERT_AR_RELEASE_*` lên **R25-11** (`25U, 11U, 0U`).
