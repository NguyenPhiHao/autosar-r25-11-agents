# Prompt 1-1: `Gpt_Types.h` (HLD-MCAL — `Gpt` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Gpt/inc/Gpt_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_GPTDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `590-650`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/gpt/database_gpt_autosar.xlsx`, `docs/system-analysis-design/gpt/`

## Requirements
Include `Std_Types.h` và `Gpt_Ipc_Types.h`. Khai báo `Gpt_ConfigType` (chứa con trỏ config IPC) và `Gpt_ModuleStateType` (`UNINIT`/`INIT`) cùng các enum/struct đặc tả R25-11 của `Gpt`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Gpt_XXXXX`.
