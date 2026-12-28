# Prompt 1-1: `Mcu_Ipc.h` (IPC-MCAL — `Mcu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Mcu/inc/Mcu_Ipc.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_MCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `104-160`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/mcu/database_mcu_autosar.xlsx`, `docs/system-analysis-design/mcu/`

## Requirements
Khai báo hàm wrapper `Mcu_Ipc_*` nối `HLD-MCAL` <-> `IP_MCAL` và mã trạng thái trả về (`MCU_IPC_OK`, mã lỗi map về DET). Include `Mcu_Ip.h`, `Std_Types.h` (không dùng `StandardTypes.h`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Mcu_XXXXX`.
