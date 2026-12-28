# Prompt 1-1: `Adc_VersionInfo.h` (HLD-MCAL — `Adc` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Adc/inc/Adc_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ADCDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `385-430`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/adc/database_adc_autosar.xlsx`, `docs/system-analysis-design/adc/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `ADC_VENDOR_ID (0x0FU)`
- `ADC_MODULE_ID (123U)`
- `ADC_AR_RELEASE_MAJOR_VERSION (25U)`
- `ADC_AR_RELEASE_MINOR_VERSION (11U)`
- `ADC_AR_RELEASE_REVISION_VERSION (0U)`
- `ADC_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Adc_XXXXX`.
