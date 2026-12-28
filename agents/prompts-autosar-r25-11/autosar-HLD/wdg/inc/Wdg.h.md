# Prompt 1-1: `Wdg.h` (HLD-MCAL — `Wdg` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Wdg/inc/Wdg.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_WatchdogDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `695-720`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/wdg/database_wdg_autosar.xlsx`, `docs/system-analysis-design/wdg/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Wdg` (bọc `MemMap.h`, `extern "C"`, guard `WDG_H`).

## APIs bắt buộc
- `Wdg_Init()`
- `Wdg_SetMode()`
- `Wdg_SetTriggerCondition()`
- `Wdg_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Wdg_XXXXX`.
