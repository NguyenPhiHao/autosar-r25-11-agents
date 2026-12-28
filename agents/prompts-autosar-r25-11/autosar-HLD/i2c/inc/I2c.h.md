# Prompt 1-1: `I2c.h` (HLD-MCAL — `I2c` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/I2c/inc/I2c.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_I2CDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `830-875`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/i2c/database_i2c_autosar.xlsx`, `docs/system-analysis-design/i2c/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `I2c` (bọc `MemMap.h`, `extern "C"`, guard `I2C_H`).

## APIs bắt buộc
- `I2c_Init()`
- `I2c_DeInit()`
- `I2c_SyncTransmit()`
- `I2c_AsyncTransmit()`
- `I2c_GetStatus()`
- `I2c_GetVersionInfo()`
- `I2c_MainFunction()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_I2c_XXXXX`.
