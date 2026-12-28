# Prompt 1-1: `Wdg_VersionInfo.h` (HLD-MCAL — `Wdg` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Wdg/inc/Wdg_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_WatchdogDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `695-720`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/wdg/database_wdg_autosar.xlsx`, `docs/system-analysis-design/wdg/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `WDG_VENDOR_ID (0x0FU)`
- `WDG_MODULE_ID (102U)`
- `WDG_AR_RELEASE_MAJOR_VERSION (25U)`
- `WDG_AR_RELEASE_MINOR_VERSION (11U)`
- `WDG_AR_RELEASE_REVISION_VERSION (0U)`
- `WDG_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Wdg_XXXXX`.
