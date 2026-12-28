# Prompt 1-1: `Wdg_Ip.h` (IP-MCAL — `Wdg` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Wdg/inc/Wdg_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_WatchdogDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `695-720`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/wdg/database_wdg_autosar.xlsx`, `docs/system-analysis-design/wdg/`

## Requirements
Khai báo API driver phần cứng thuần túy `Wdg_Ip_*` cho **IWDG (LSI 32kHz), WWDG (APB1)** (LSI / APB1). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Wdg_XXXXX`.
