# Prompt 1-1: `Fls_Ip_Types.h` (IP-MCAL — `Fls` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Fls/inc/Fls_Ip_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_FlashDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `73-103`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/fls/database_fls_autosar.xlsx`, `docs/system-analysis-design/fls/`

## Requirements
Khai báo `Fls_Ip_ConfigType`, `Fls_Ip_StatusType` và các struct cấu hình thanh ghi thuần phần cứng cho **FLASH (1MB internal, Sectors 0-11)** (`volatile uint32`, hậu tố `U`/`UL`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Fls_XXXXX`.
