# Prompt 1-1: `Ocu_Ip_Types.h` (IP-MCAL — `Ocu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Ocu/inc/Ocu_Ip_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_OCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/ocu/database_ocu_autosar.xlsx`, `docs/system-analysis-design/ocu/`

## Requirements
Khai báo `Ocu_Ip_ConfigType`, `Ocu_Ip_StatusType` và các struct cấu hình thanh ghi thuần phần cứng cho **TIM1-TIM5, TIM8 (Output Compare)** (`volatile uint32`, hậu tố `U`/`UL`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Ocu_XXXXX`.
