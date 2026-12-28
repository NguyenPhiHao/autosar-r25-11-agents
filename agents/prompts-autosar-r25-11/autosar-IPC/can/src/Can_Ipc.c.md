# Prompt 1-1: `Can_Ipc.c` (IPC-MCAL — `Can` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Can/src/Can_Ipc.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_CANDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1075-1125`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/can/database_can_autosar.xlsx`, `docs/system-analysis-design/can/`

## Requirements
Cài đặt toàn bộ hàm wrapper `Can_Ipc_*`: kiểm tra `NULL_PTR`, chuyển đổi tham số an toàn và gọi xuống `Can_Ip_*`. Không truy cập thanh ghi STM32F407 trực tiếp, không gọi ngược lên `HLD-MCAL`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Can_XXXXX`.
