# Prompt 1-1: `Ocu_Ip.c` (IP-MCAL — `Ocu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Ocu/src/Ocu_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_OCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/ocu/database_ocu_autosar.xlsx`, `docs/system-analysis-design/ocu/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **TIM1-TIM5, TIM8 (Output Compare)** (APB1/APB2). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 520-590)
- Cấu hình CCMR OCxM toggle/active/inactive; kiểm tra đồng bộ khi set CCRx mới so với CNT hiện tại.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Ocu_XXXXX`.
