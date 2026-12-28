# Prompt 1-1: `Lin_Ipc.c` (IPC-MCAL — `Lin` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Lin/src/Lin_Ipc.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_LINDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `965-1015`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/lin/database_lin_autosar.xlsx`, `docs/system-analysis-design/lin/`

## Requirements
Cài đặt toàn bộ hàm wrapper `Lin_Ipc_*`: kiểm tra `NULL_PTR`, chuyển đổi tham số an toàn và gọi xuống `Lin_Ip_*`. Không truy cập thanh ghi STM32F407 trực tiếp, không gọi ngược lên `HLD-MCAL`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Lin_XXXXX`.
