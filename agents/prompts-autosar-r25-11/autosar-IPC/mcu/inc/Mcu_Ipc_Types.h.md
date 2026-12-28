# Prompt 1-1: `Mcu_Ipc_Types.h` (IPC-MCAL — `Mcu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Mcu/inc/Mcu_Ipc_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_MCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `104-160`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/mcu/database_mcu_autosar.xlsx`, `docs/system-analysis-design/mcu/`

## Requirements
Include `Mcu_Ip_Types.h`. Khai báo `Mcu_Ipc_ConfigType` và kiểu trung gian chuyển đổi cấu hình AUTOSAR sang cấu hình IP cho `Mcu`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Mcu_XXXXX`.
