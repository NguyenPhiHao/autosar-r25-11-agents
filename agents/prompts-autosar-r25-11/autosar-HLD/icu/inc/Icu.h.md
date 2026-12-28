# Prompt 1-1: `Icu.h` (HLD-MCAL — `Icu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Icu/inc/Icu.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ICUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/icu/database_icu_autosar.xlsx`, `docs/system-analysis-design/icu/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Icu` (bọc `MemMap.h`, `extern "C"`, guard `ICU_H`).

## APIs bắt buộc
- `Icu_Init()`
- `Icu_DeInit()`
- `Icu_SetMode()`
- `Icu_SetActivationCondition()`
- `Icu_DisableNotification()`
- `Icu_EnableNotification()`
- `Icu_GetInputState()`
- `Icu_StartTimestamp()`
- `Icu_StopTimestamp()`
- `Icu_GetTimestampIndex()`
- `Icu_ResetEdgeCount()`
- `Icu_EnableEdgeCount()`
- `Icu_DisableEdgeCount()`
- `Icu_GetEdgeNumbers()`
- `Icu_StartSignalMeasurement()`
- `Icu_StopSignalMeasurement()`
- `Icu_GetTimeElapsed()`
- `Icu_GetDutyCycleValues()`
- `Icu_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Icu_XXXXX`.
