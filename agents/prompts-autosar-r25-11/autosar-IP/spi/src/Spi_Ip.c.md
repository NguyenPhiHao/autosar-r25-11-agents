# Prompt 1-1: `Spi_Ip.c` (IP-MCAL — `Spi` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Spi/src/Spi_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_SPIHandlerDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `855-920`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/spi/database_spi_autosar.xlsx`, `docs/system-analysis-design/spi/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **SPI1 (APB2), SPI2 (APB1), SPI3 (APB1)** (APB1/APB2). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 855-920)
- Chờ cờ TXE/RXNE và BSY == 0 trước khi nhả CS; dùng DMA hoặc ISR cho AsyncTransmit; timeout chống treo bus.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Spi_XXXXX`.
