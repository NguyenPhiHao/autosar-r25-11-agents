# Prompt 1-1: `Icu_Ipc.c` (IPC-MCAL — `Icu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/Icu/src/Icu_Ipc.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ICUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/icu/database_icu_autosar.xlsx`, `docs/system-analysis-design/icu/`

## Requirements
Cài đặt toàn bộ hàm wrapper `Icu_Ipc_*`: kiểm tra `NULL_PTR`, chuyển đổi tham số an toàn và gọi xuống `Icu_Ip_*`. Không truy cập thanh ghi STM32F407 trực tiếp, không gọi ngược lên `HLD-MCAL`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Icu_XXXXX`.
