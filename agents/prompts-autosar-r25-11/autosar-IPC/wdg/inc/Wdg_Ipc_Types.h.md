# Prompt 1-1: `Wdg_Ipc_Types.h` (IPC-MCAL — `Wdg` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Wdg/inc/Wdg_Ipc_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_WatchdogDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `695-720`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/wdg/database_wdg_autosar.xlsx`, `docs/system-analysis-design/wdg/`

## Requirements
Include `Wdg_Ip_Types.h`. Khai báo `Wdg_Ipc_ConfigType` và kiểu trung gian chuyển đổi cấu hình AUTOSAR sang cấu hình IP cho `Wdg`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Wdg_XXXXX`.
