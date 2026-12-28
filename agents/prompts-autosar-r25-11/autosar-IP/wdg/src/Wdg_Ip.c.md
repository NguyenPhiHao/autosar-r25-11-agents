# Prompt 1-1: `Wdg_Ip.c` (IP-MCAL — `Wdg` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Wdg/src/Wdg_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_WatchdogDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `695-720`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/wdg/database_wdg_autosar.xlsx`, `docs/system-analysis-design/wdg/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **IWDG (LSI 32kHz), WWDG (APB1)** (LSI / APB1). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 695-720)
- IWDG key sequence: 0x5555U (unlock), 0xAAAAU (reload), 0xCCCCU (start); WWDG không được feed ngoài cửa sổ.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Wdg_XXXXX`.
