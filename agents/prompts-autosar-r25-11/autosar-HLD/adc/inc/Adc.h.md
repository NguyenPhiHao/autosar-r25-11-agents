# Prompt 1-1: `Adc.h` (HLD-MCAL — `Adc` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Adc/inc/Adc.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ADCDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `385-430`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/adc/database_adc_autosar.xlsx`, `docs/system-analysis-design/adc/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Adc` (bọc `MemMap.h`, `extern "C"`, guard `ADC_H`).

## APIs bắt buộc
- `Adc_Init()`
- `Adc_DeInit()`
- `Adc_SetupResultBuffer()`
- `Adc_StartGroupConversion()`
- `Adc_StopGroupConversion()`
- `Adc_ReadGroup()`
- `Adc_EnableHardwareTrigger()`
- `Adc_DisableHardwareTrigger()`
- `Adc_EnableGroupNotification()`
- `Adc_DisableGroupNotification()`
- `Adc_GetGroupStatus()`
- `Adc_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Adc_XXXXX`.
