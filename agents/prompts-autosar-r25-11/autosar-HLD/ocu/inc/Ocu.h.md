# Prompt 1-1: `Ocu.h` (HLD-MCAL — `Ocu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Ocu/inc/Ocu.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_OCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/ocu/database_ocu_autosar.xlsx`, `docs/system-analysis-design/ocu/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Ocu` (bọc `MemMap.h`, `extern "C"`, guard `OCU_H`).

## APIs bắt buộc
- `Ocu_Init()`
- `Ocu_DeInit()`
- `Ocu_StartChannel()`
- `Ocu_StopChannel()`
- `Ocu_SetPinState()`
- `Ocu_SetPinAction()`
- `Ocu_GetCounter()`
- `Ocu_SetAbsoluteThreshold()`
- `Ocu_SetRelativeThreshold()`
- `Ocu_DisableNotification()`
- `Ocu_EnableNotification()`
- `Ocu_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Ocu_XXXXX`.
