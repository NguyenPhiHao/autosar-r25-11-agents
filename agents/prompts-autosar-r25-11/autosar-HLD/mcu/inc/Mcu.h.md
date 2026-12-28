# Prompt 1-1: `Mcu.h` (HLD-MCAL — `Mcu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Mcu/inc/Mcu.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_MCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `104-160`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/mcu/database_mcu_autosar.xlsx`, `docs/system-analysis-design/mcu/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Mcu` (bọc `MemMap.h`, `extern "C"`, guard `MCU_H`).

## APIs bắt buộc
- `Mcu_Init()`
- `Mcu_InitRamSection()`
- `Mcu_InitClock()`
- `Mcu_DistributePllClock()`
- `Mcu_GetPllStatus()`
- `Mcu_GetResetReason()`
- `Mcu_GetResetRawValue()`
- `Mcu_PerformReset()`
- `Mcu_SetMode()`
- `Mcu_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Mcu_XXXXX`.
