# Prompt 1-1: `Lin_VersionInfo.h` (HLD-MCAL — `Lin` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Lin/inc/Lin_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_LINDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `965-1015`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/lin/database_lin_autosar.xlsx`, `docs/system-analysis-design/lin/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `LIN_VENDOR_ID (0x0FU)`
- `LIN_MODULE_ID (82U)`
- `LIN_AR_RELEASE_MAJOR_VERSION (25U)`
- `LIN_AR_RELEASE_MINOR_VERSION (11U)`
- `LIN_AR_RELEASE_REVISION_VERSION (0U)`
- `LIN_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Lin_XXXXX`.
