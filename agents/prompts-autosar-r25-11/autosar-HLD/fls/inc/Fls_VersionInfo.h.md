# Prompt 1-1: `Fls_VersionInfo.h` (HLD-MCAL — `Fls` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Fls/inc/Fls_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_FlashDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `73-103`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/fls/database_fls_autosar.xlsx`, `docs/system-analysis-design/fls/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `FLS_VENDOR_ID (0x0FU)`
- `FLS_MODULE_ID (92U)`
- `FLS_AR_RELEASE_MAJOR_VERSION (25U)`
- `FLS_AR_RELEASE_MINOR_VERSION (11U)`
- `FLS_AR_RELEASE_REVISION_VERSION (0U)`
- `FLS_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Fls_XXXXX`.
