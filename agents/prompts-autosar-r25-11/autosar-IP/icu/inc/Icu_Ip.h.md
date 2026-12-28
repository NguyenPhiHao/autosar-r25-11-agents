# Prompt 1-1: `Icu_Ip.h` (IP-MCAL — `Icu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Icu/inc/Icu_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ICUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/icu/database_icu_autosar.xlsx`, `docs/system-analysis-design/icu/`

## Requirements
Khai báo API driver phần cứng thuần túy `Icu_Ip_*` cho **TIM2-TIM5 / TIM1, TIM8 (Input Capture)** (APB1/APB2). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Icu_XXXXX`.
