# Prompt 1-1: `Icu_VersionInfo.h` (HLD-MCAL — `Icu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Icu/inc/Icu_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ICUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/icu/database_icu_autosar.xlsx`, `docs/system-analysis-design/icu/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `ICU_VENDOR_ID (0x0FU)`
- `ICU_MODULE_ID (122U)`
- `ICU_AR_RELEASE_MAJOR_VERSION (25U)`
- `ICU_AR_RELEASE_MINOR_VERSION (11U)`
- `ICU_AR_RELEASE_REVISION_VERSION (0U)`
- `ICU_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Icu_XXXXX`.
