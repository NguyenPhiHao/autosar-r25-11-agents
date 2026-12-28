# Prompt sinh file: `Port_Gpio_Ip_Types.h` (IP-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/02_MCAL_IP/Port/include/Port_Gpio_Ip_Types.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Std_Types.h"`
- `#include "Port_Gpio_Ip_Devassert.h"`

## 3. Macros & Constants chính
- (Không có)

## 4. Kiểu dữ liệu (`typedef`)
- `Port_Gpio_Ip_StatusType`
- `Port_Gpio_Ip_PinListType`
- `Port_Gpio_Ip_PinInfoType`
- `Port_Gpio_Ip_PinSettingType`
- `Port_Gpio_Ip_PortPinType`
- `Port_Gpio_Ip_PinConfigType`
- `Port_Gpio_Ip_UnusedPinConfigType`
- `Port_Gpio_Ip_ConfigType`

## 5. Hàm cần cài đặt / khai báo
- (Không có)

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Rà soát phiên bản AUTOSAR R25-11 (`25U, 11U, 0U`), kiểm tra `NULL_PTR` và tuân thủ MISRA C:2012 không warning.
