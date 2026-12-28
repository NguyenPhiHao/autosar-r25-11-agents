# Prompt 1-1: `Eth_Ip.h` (IP-MCAL — `Eth` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Eth/inc/Eth_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_EthernetDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1130-1210`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/eth/database_eth_autosar.xlsx`, `docs/system-analysis-design/eth/`

## Requirements
Khai báo API driver phần cứng thuần túy `Eth_Ip_*` cho **ETH MAC + DMA (RMII/MII)** (AHB1 (ETHMACEN/TXEN/RXEN)). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Eth_XXXXX`.
