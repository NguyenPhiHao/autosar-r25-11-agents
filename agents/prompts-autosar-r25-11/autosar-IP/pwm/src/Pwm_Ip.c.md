# Prompt 1-1: `Pwm_Ip.c` (IP-MCAL — `Pwm` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Pwm/src/Pwm_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_PWMDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/pwm/database_pwm_autosar.xlsx`, `docs/system-analysis-design/pwm/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **TIM1, TIM8, TIM2-TIM5 (OC/PWM mode)** (APB1/APB2). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 520-590)
- Duty cycle AUTOSAR 0x0000 (0%) .. 0x8000 (100%); với TIM1/TIM8 phải bật MOE trong BDTR; dùng preload (OCxPE/ARPE).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Pwm_XXXXX`.
