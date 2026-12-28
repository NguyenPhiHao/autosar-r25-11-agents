# Prompt 1-1: `Pwm_VersionInfo.h` (HLD-MCAL — `Pwm` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Pwm/inc/Pwm_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_PWMDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/pwm/database_pwm_autosar.xlsx`, `docs/system-analysis-design/pwm/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `PWM_VENDOR_ID (0x0FU)`
- `PWM_MODULE_ID (121U)`
- `PWM_AR_RELEASE_MAJOR_VERSION (25U)`
- `PWM_AR_RELEASE_MINOR_VERSION (11U)`
- `PWM_AR_RELEASE_REVISION_VERSION (0U)`
- `PWM_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Pwm_XXXXX`.
