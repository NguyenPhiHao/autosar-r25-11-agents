# Prompt 1-1: `Icu_Ip_Types.h` (IP-MCAL — `Icu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Icu/inc/Icu_Ip_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ICUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/icu/database_icu_autosar.xlsx`, `docs/system-analysis-design/icu/`

## Requirements
Khai báo `Icu_Ip_ConfigType`, `Icu_Ip_StatusType` và các struct cấu hình thanh ghi thuần phần cứng cho **TIM2-TIM5 / TIM1, TIM8 (Input Capture)** (`volatile uint32`, hậu tố `U`/`UL`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Icu_XXXXX`.
