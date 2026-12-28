# Prompt 1-1: `Adc_Types.h` (HLD-MCAL — `Adc` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Adc/inc/Adc_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ADCDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `385-430`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/adc/database_adc_autosar.xlsx`, `docs/system-analysis-design/adc/`

## Requirements
Include `Std_Types.h` và `Adc_Ipc_Types.h`. Khai báo `Adc_ConfigType` (chứa con trỏ config IPC) và `Adc_ModuleStateType` (`UNINIT`/`INIT`) cùng các enum/struct đặc tả R25-11 của `Adc`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Adc_XXXXX`.
