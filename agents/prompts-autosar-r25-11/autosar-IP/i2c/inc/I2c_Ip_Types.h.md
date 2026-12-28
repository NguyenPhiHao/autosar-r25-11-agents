# Prompt 1-1: `I2c_Ip_Types.h` (IP-MCAL — `I2c` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/I2c/inc/I2c_Ip_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_I2CDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `830-875`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/i2c/database_i2c_autosar.xlsx`, `docs/system-analysis-design/i2c/`

## Requirements
Khai báo `I2c_Ip_ConfigType`, `I2c_Ip_StatusType` và các struct cấu hình thanh ghi thuần phần cứng cho **I2C1, I2C2, I2C3** (`volatile uint32`, hậu tố `U`/`UL`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_I2c_XXXXX`.
