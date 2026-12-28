# Prompt 1-1: `Eth_Ipc_Types.h` (IPC-MCAL — `Eth` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Eth/inc/Eth_Ipc_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_EthernetDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1130-1210`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/eth/database_eth_autosar.xlsx`, `docs/system-analysis-design/eth/`

## Requirements
Include `Eth_Ip_Types.h`. Khai báo `Eth_Ipc_ConfigType` và kiểu trung gian chuyển đổi cấu hình AUTOSAR sang cấu hình IP cho `Eth`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Eth_XXXXX`.
