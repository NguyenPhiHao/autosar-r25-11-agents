# Prompt 1-1: `Fls_Ipc_Types.h` (IPC-MCAL — `Fls` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Fls/inc/Fls_Ipc_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_FlashDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `73-103`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/fls/database_fls_autosar.xlsx`, `docs/system-analysis-design/fls/`

## Requirements
Include `Fls_Ip_Types.h`. Khai báo `Fls_Ipc_ConfigType` và kiểu trung gian chuyển đổi cấu hình AUTOSAR sang cấu hình IP cho `Fls`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Fls_XXXXX`.
