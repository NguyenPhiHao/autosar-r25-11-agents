# Prompt 1-1: `Pwm_Ip_Types.h` (IP-MCAL — `Pwm` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Pwm/inc/Pwm_Ip_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_PWMDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/pwm/database_pwm_autosar.xlsx`, `docs/system-analysis-design/pwm/`

## Requirements
Khai báo `Pwm_Ip_ConfigType`, `Pwm_Ip_StatusType` và các struct cấu hình thanh ghi thuần phần cứng cho **TIM1, TIM8, TIM2-TIM5 (OC/PWM mode)** (`volatile uint32`, hậu tố `U`/`UL`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Pwm_XXXXX`.
