# Prompt 1-1: `Lin_Ip.h` (IP-MCAL — `Lin` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Lin/inc/Lin_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_LINDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `965-1015`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/lin/database_lin_autosar.xlsx`, `docs/system-analysis-design/lin/`

## Requirements
Khai báo API driver phần cứng thuần túy `Lin_Ip_*` cho **USART1-3, UART4-5, USART6 (LIN mode)** (APB1/APB2). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Lin_XXXXX`.
