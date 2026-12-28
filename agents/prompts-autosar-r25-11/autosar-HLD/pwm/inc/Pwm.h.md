# Prompt 1-1: `Pwm.h` (HLD-MCAL — `Pwm` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Pwm/inc/Pwm.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_PWMDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/pwm/database_pwm_autosar.xlsx`, `docs/system-analysis-design/pwm/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Pwm` (bọc `MemMap.h`, `extern "C"`, guard `PWM_H`).

## APIs bắt buộc
- `Pwm_Init()`
- `Pwm_DeInit()`
- `Pwm_SetDutyCycle()`
- `Pwm_SetPeriodAndDuty()`
- `Pwm_SetOutputToIdle()`
- `Pwm_GetOutputState()`
- `Pwm_DisableNotification()`
- `Pwm_EnableNotification()`
- `Pwm_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Pwm_XXXXX`.
