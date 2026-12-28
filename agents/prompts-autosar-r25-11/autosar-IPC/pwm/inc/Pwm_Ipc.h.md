# Prompt 1-1: `Pwm_Ipc.h` (IPC-MCAL — `Pwm` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Pwm/inc/Pwm_Ipc.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_PWMDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/pwm/database_pwm_autosar.xlsx`, `docs/system-analysis-design/pwm/`

## Requirements
Khai báo hàm wrapper `Pwm_Ipc_*` nối `HLD-MCAL` <-> `IP_MCAL` và mã trạng thái trả về (`PWM_IPC_OK`, mã lỗi map về DET). Include `Pwm_Ip.h`, `Std_Types.h` (không dùng `StandardTypes.h`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Pwm_XXXXX`.
