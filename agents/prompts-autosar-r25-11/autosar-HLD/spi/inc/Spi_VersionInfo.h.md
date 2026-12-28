# Prompt 1-1: `Spi_VersionInfo.h` (HLD-MCAL — `Spi` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Spi/inc/Spi_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_SPIHandlerDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `855-920`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/spi/database_spi_autosar.xlsx`, `docs/system-analysis-design/spi/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `SPI_VENDOR_ID (0x0FU)`
- `SPI_MODULE_ID (83U)`
- `SPI_AR_RELEASE_MAJOR_VERSION (25U)`
- `SPI_AR_RELEASE_MINOR_VERSION (11U)`
- `SPI_AR_RELEASE_REVISION_VERSION (0U)`
- `SPI_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Spi_XXXXX`.
