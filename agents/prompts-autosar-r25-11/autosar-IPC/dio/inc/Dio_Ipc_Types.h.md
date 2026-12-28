# Prompt sinh file: `Dio_Ipc_Types.h` (IPC-MCAL — Module `Dio` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/01_MCAL_IPC/Dio/include/Dio_Ipc_Types.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Dio_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Dio_XXXXX]` từ `agents/state/dio/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Dio_Gpio_Ip_Types.h"`

## 3. Macros & Constants chính
- (Không có)

## 4. Kiểu dữ liệu (`typedef`)
- `Dio_Ipc_ChannelType_u16`
- `Dio_Ipc_LevelType_u8`
- `Dio_Ipc_PortType_u8`
- `Dio_Ipc_PortLevelType_u16`
- `Dio_Ipc_ChannelGroupType`
- `Dio_Ipc_ConfigType`

## 5. Hàm cần cài đặt / khai báo
- (Không có)

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Rà soát phiên bản AUTOSAR R25-11 (`25U, 11U, 0U`), kiểm tra `NULL_PTR` và tuân thủ MISRA C:2012 không warning.
