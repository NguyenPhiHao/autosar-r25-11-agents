# Prompt 1-1: `Gpt_Ip.c` (IP-MCAL — `Gpt` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Gpt/src/Gpt_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_GPTDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `590-650`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/gpt/database_gpt_autosar.xlsx`, `docs/system-analysis-design/gpt/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **TIM2, TIM3, TIM4, TIM5** (APB1 (TIMxEN)). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 590-650)
- Xóa cờ UIF trong TIMx->SR bằng ghi 0 (rc_w0); không đọc-sửa-ghi cả thanh ghi SR. Bảo vệ notification bằng SchM.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Gpt_XXXXX`.
