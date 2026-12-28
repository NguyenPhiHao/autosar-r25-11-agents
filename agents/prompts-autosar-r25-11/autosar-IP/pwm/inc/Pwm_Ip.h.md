# Prompt 1-1: `Pwm_Ip.h` (IP-MCAL — `Pwm` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Pwm/inc/Pwm_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_PWMDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/pwm/database_pwm_autosar.xlsx`, `docs/system-analysis-design/pwm/`

## Requirements
Khai báo API driver phần cứng thuần túy `Pwm_Ip_*` cho **TIM1, TIM8, TIM2-TIM5 (OC/PWM mode)** (APB1/APB2). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Pwm_XXXXX`.
