# Prompt 1-1: `Gpt_Ip.h` (IP-MCAL — `Gpt` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Gpt/inc/Gpt_Ip.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_GPTDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `590-650`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/gpt/database_gpt_autosar.xlsx`, `docs/system-analysis-design/gpt/`

## Requirements
Khai báo API driver phần cứng thuần túy `Gpt_Ip_*` cho **TIM2, TIM3, TIM4, TIM5** (APB1 (TIMxEN)). **CẤM** include `Det.h`, `Dem.h` hoặc gọi ngược lên `IPC`/`HLD`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Gpt_XXXXX`.
