# Prompt 1-1: `Eth.c` (HLD-MCAL — `Eth` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Eth/src/Eth.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_EthernetDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1130-1210`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/eth/database_eth_autosar.xlsx`, `docs/system-analysis-design/eth/`

## Requirements
Cài đặt đầy đủ Public API của `Eth`: kiểm tra chéo version với `Eth_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_Eth` và gọi xuống `Eth_Ipc_*`.

## APIs bắt buộc
- `Eth_Init()`
- `Eth_SetControllerMode()`
- `Eth_GetControllerMode()`
- `Eth_GetPhysAddr()`
- `Eth_SetPhysAddr()`
- `Eth_UpdatePhysAddrFilter()`
- `Eth_WriteMii()`
- `Eth_ReadMii()`
- `Eth_ProvideTxBuffer()`
- `Eth_Transmit()`
- `Eth_Receive()`
- `Eth_TxConfirmation()`
- `Eth_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Eth_XXXXX`.
