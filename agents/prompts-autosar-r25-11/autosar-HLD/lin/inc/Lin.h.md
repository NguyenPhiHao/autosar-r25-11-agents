# Prompt 1-1: `Lin.h` (HLD-MCAL — `Lin` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Lin/inc/Lin.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_LINDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `965-1015`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/lin/database_lin_autosar.xlsx`, `docs/system-analysis-design/lin/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Lin` (bọc `MemMap.h`, `extern "C"`, guard `LIN_H`).

## APIs bắt buộc
- `Lin_Init()`
- `Lin_CheckWakeup()`
- `Lin_GetVersionInfo()`
- `Lin_SendFrame()`
- `Lin_GoToSleep()`
- `Lin_GoToSleepInternal()`
- `Lin_Wakeup()`
- `Lin_WakeupInternal()`
- `Lin_GetStatus()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Lin_XXXXX`.
