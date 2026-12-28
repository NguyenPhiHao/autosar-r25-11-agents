# Prompt 1-1: `Lin_Ip.c` (IP-MCAL — `Lin` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Lin/src/Lin_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_LINDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `965-1015`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/lin/database_lin_autosar.xlsx`, `docs/system-analysis-design/lin/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **USART1-3, UART4-5, USART6 (LIN mode)** (APB1/APB2). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 965-1015)
- Bật LINEN trong CR2, tạo Break field qua SBK, tính parity cho PID và checksum Classic/Enhanced theo spec.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Lin_XXXXX`.
