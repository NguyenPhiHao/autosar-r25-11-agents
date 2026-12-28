# Prompt 1-1: `Adc_Ip.h` (IP-MCAL — `Adc` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Adc/inc/Adc_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ADCDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `385-430`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/adc/database_adc_autosar.xlsx`, `docs/system-analysis-design/adc/`

## Requirements
Khai báo API driver phần cứng thuần túy `Adc_Ip_*` cho **ADC1, ADC2, ADC3, ADC_CCR** (APB2 (ADC1EN/2EN/3EN)). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Adc_XXXXX`.
