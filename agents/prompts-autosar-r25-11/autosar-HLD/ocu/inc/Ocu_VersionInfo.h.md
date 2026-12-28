# Prompt 1-1: `Ocu_VersionInfo.h` (HLD-MCAL — `Ocu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Ocu/inc/Ocu_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_OCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/ocu/database_ocu_autosar.xlsx`, `docs/system-analysis-design/ocu/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `OCU_VENDOR_ID (0x0FU)`
- `OCU_MODULE_ID (125U)`
- `OCU_AR_RELEASE_MAJOR_VERSION (25U)`
- `OCU_AR_RELEASE_MINOR_VERSION (11U)`
- `OCU_AR_RELEASE_REVISION_VERSION (0U)`
- `OCU_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Ocu_XXXXX`.
