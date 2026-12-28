# Prompt 1-1: `Spi_Types.h` (HLD-MCAL — `Spi` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Spi/inc/Spi_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_SPIHandlerDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `855-920`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/spi/database_spi_autosar.xlsx`, `docs/system-analysis-design/spi/`

## Requirements
Include `Std_Types.h` và `Spi_Ipc_Types.h`. Khai báo `Spi_ConfigType` (chứa con trỏ config IPC) và `Spi_ModuleStateType` (`UNINIT`/`INIT`) cùng các enum/struct đặc tả R25-11 của `Spi`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Spi_XXXXX`.
