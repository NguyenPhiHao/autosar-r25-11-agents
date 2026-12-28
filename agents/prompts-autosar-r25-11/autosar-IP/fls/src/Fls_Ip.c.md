# Prompt 1-1: `Fls_Ip.c` (IP-MCAL — `Fls` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Fls/src/Fls_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_FlashDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `73-103`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/fls/database_fls_autosar.xlsx`, `docs/system-analysis-design/fls/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **FLASH (1MB internal, Sectors 0-11)** (AHB1). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 73-103)
- Unlock bằng KEY1=0x45670123UL, KEY2=0xCDEF89ABUL; chờ BSY==0; KHÔNG xóa sector đang chứa vector table/code đang chạy; hỗ trợ non-blocking qua MainFunction.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Fls_XXXXX`.
