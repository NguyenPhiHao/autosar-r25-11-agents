# Prompt 1-1: `Lin_Ipc_Types.h` (IPC-MCAL — `Lin` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Lin/inc/Lin_Ipc_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_LINDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `965-1015`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/lin/database_lin_autosar.xlsx`, `docs/system-analysis-design/lin/`

## Requirements
Include `Lin_Ip_Types.h`. Khai báo `Lin_Ipc_ConfigType` và kiểu trung gian chuyển đổi cấu hình AUTOSAR sang cấu hình IP cho `Lin`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Lin_XXXXX`.
