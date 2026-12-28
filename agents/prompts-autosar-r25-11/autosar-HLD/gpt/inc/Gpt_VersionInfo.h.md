# Prompt 1-1: `Gpt_VersionInfo.h` (HLD-MCAL — `Gpt` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Gpt/inc/Gpt_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_GPTDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `590-650`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/gpt/database_gpt_autosar.xlsx`, `docs/system-analysis-design/gpt/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `GPT_VENDOR_ID (0x0FU)`
- `GPT_MODULE_ID (100U)`
- `GPT_AR_RELEASE_MAJOR_VERSION (25U)`
- `GPT_AR_RELEASE_MINOR_VERSION (11U)`
- `GPT_AR_RELEASE_REVISION_VERSION (0U)`
- `GPT_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Gpt_XXXXX`.
