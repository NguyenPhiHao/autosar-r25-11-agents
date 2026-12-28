# Prompt 1-1: `Eth_Types.h` (HLD-MCAL — `Eth` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Eth/inc/Eth_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_EthernetDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1130-1210`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/eth/database_eth_autosar.xlsx`, `docs/system-analysis-design/eth/`

## Requirements
Include `Std_Types.h` và `Eth_Ipc_Types.h`. Khai báo `Eth_ConfigType` (chứa con trỏ config IPC) và `Eth_ModuleStateType` (`UNINIT`/`INIT`) cùng các enum/struct đặc tả R25-11 của `Eth`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Eth_XXXXX`.
