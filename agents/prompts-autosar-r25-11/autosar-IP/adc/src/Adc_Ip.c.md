# Prompt 1-1: `Adc_Ip.c` (IP-MCAL — `Adc` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Adc/src/Adc_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ADCDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `385-430`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/adc/database_adc_autosar.xlsx`, `docs/system-analysis-design/adc/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **ADC1, ADC2, ADC3, ADC_CCR** (APB2 (ADC1EN/2EN/3EN)). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 385-430)
- Cấu hình prescaler ADCPRE <= 36MHz, bật ADON, dùng DMA hoặc EOC ISR để đọc DR không bị overrun (OVR).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Adc_XXXXX`.
