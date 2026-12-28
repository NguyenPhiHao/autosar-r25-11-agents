# Prompt 1-1: `Mcu_Ip.h` (IP-MCAL — `Mcu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Mcu/inc/Mcu_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_MCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `104-160`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/mcu/database_mcu_autosar.xlsx`, `docs/system-analysis-design/mcu/`

## Requirements
Khai báo API driver phần cứng thuần túy `Mcu_Ip_*` cho **RCC, PWR, FLASH ACR, SCB->AIRCR** (AHB1/APB1/APB2 + HSE/HSI/PLL). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Mcu_XXXXX`.
