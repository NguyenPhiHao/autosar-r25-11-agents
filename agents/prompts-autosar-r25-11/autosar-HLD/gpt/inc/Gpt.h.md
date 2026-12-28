# Prompt 1-1: `Gpt.h` (HLD-MCAL — `Gpt` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Gpt/inc/Gpt.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_GPTDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `590-650`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/gpt/database_gpt_autosar.xlsx`, `docs/system-analysis-design/gpt/`

## Requirements
Khai báo Instance ID, mã lỗi DET/Runtime, Service IDs, Typedefs công khai và prototype toàn bộ Public API của `Gpt` (bọc `MemMap.h`, `extern "C"`, guard `GPT_H`).

## APIs bắt buộc
- `Gpt_Init()`
- `Gpt_DeInit()`
- `Gpt_GetTimeElapsed()`
- `Gpt_GetTimeRemaining()`
- `Gpt_StartTimer()`
- `Gpt_StopTimer()`
- `Gpt_EnableNotification()`
- `Gpt_DisableNotification()`
- `Gpt_SetMode()`
- `Gpt_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Gpt_XXXXX`.
