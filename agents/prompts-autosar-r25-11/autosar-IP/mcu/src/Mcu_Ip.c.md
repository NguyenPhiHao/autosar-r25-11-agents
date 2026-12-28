# Prompt 1-1: `Mcu_Ip.c` (IP-MCAL — `Mcu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Mcu/src/Mcu_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_MCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `104-160`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/mcu/database_mcu_autosar.xlsx`, `docs/system-analysis-design/mcu/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **RCC, PWR, FLASH ACR, SCB->AIRCR** (AHB1/APB1/APB2 + HSE/HSI/PLL). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 104-160)
- Thiết lập Flash Latency (FLASH->ACR.LATENCY) trước khi tăng SYSCLK lên 168MHz; chờ HSERDY/PLLRDY bằng timeout hữu hạn.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Mcu_XXXXX`.
