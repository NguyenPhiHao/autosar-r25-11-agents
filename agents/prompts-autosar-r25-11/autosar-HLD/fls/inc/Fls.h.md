# Prompt 1-1: `Fls.h` (HLD-MCAL — `Fls` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Fls/inc/Fls.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_FlashDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `73-103`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/fls/database_fls_autosar.xlsx`, `docs/system-analysis-design/fls/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Fls` (bọc `MemMap.h`, `extern "C"`, guard `FLS_H`).

## APIs bắt buộc
- `Fls_Init()`
- `Fls_Erase()`
- `Fls_Write()`
- `Fls_Cancel()`
- `Fls_GetStatus()`
- `Fls_GetJobResult()`
- `Fls_MainFunction()`
- `Fls_Read()`
- `Fls_Compare()`
- `Fls_SetMode()`
- `Fls_BlankCheck()`
- `Fls_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Fls_XXXXX`.
