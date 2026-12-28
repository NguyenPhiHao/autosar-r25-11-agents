# Prompt 1-1: `Eth_Ip.c` (IP-MCAL — `Eth` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Eth/src/Eth_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_EthernetDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1130-1210`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/eth/database_eth_autosar.xlsx`, `docs/system-analysis-design/eth/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **ETH MAC + DMA (RMII/MII)** (AHB1 (ETHMACEN/TXEN/RXEN)). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 1130-1210)
- Căn chỉnh DMA descriptor 4-byte/8-byte, cấu hình PHY qua MDIO/MDC (SMI), quản lý ring buffer RX/TX không leak descriptor.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Eth_XXXXX`.
