# Prompt 1-1: `Spi_Ipc.h` (IPC-MCAL — `Spi` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Spi/inc/Spi_Ipc.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_SPIHandlerDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `855-920`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/spi/database_spi_autosar.xlsx`, `docs/system-analysis-design/spi/`

## Requirements
Khai báo hàm wrapper `Spi_Ipc_*` nối `HLD-MCAL` <-> `IP_MCAL` và mã trạng thái trả về (`SPI_IPC_OK`, mã lỗi map về DET). Include `Spi_Ip.h`, `Std_Types.h` (không dùng `StandardTypes.h`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Spi_XXXXX`.
