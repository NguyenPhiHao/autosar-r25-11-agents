# Prompt 1-1: `Can.h` (HLD-MCAL — `Can` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Can/inc/Can.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_CANDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1075-1125`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/can/database_can_autosar.xlsx`, `docs/system-analysis-design/can/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Can` (bọc `MemMap.h`, `extern "C"`, guard `CAN_H`).

## APIs bắt buộc
- `Can_Init()`
- `Can_DeInit()`
- `Can_GetVersionInfo()`
- `Can_SetBaudrate()`
- `Can_SetControllerMode()`
- `Can_DisableControllerInterrupts()`
- `Can_EnableControllerInterrupts()`
- `Can_CheckWakeup()`
- `Can_GetControllerErrorState()`
- `Can_GetControllerMode()`
- `Can_Write()`
- `Can_MainFunction_Write()`
- `Can_MainFunction_Read()`
- `Can_MainFunction_BusOff()`
- `Can_MainFunction_Mode()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Can_XXXXX`.
