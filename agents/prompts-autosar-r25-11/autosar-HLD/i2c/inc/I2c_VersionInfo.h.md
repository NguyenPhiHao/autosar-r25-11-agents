# Prompt 1-1: `I2c_VersionInfo.h` (HLD-MCAL — `I2c` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/I2c/inc/I2c_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_I2CDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `830-875`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/i2c/database_i2c_autosar.xlsx`, `docs/system-analysis-design/i2c/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `I2C_VENDOR_ID (0x0FU)`
- `I2C_MODULE_ID (255U)`
- `I2C_AR_RELEASE_MAJOR_VERSION (25U)`
- `I2C_AR_RELEASE_MINOR_VERSION (11U)`
- `I2C_AR_RELEASE_REVISION_VERSION (0U)`
- `I2C_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_I2c_XXXXX`.
