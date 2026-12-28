# Prompt 1-1: `Eth_Ipc.c` (IPC-MCAL — `Eth` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Eth/src/Eth_Ipc.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_EthernetDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1130-1210`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/eth/database_eth_autosar.xlsx`, `docs/system-analysis-design/eth/`

## Requirements
Cài đặt toàn bộ hàm wrapper `Eth_Ipc_*`: kiểm tra `NULL_PTR`, chuyển đổi tham số an toàn và gọi xuống `Eth_Ip_*`. Không truy cập thanh ghi STM32F407 trực tiếp, không gọi ngược lên `HLD-MCAL`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Eth_XXXXX`.
