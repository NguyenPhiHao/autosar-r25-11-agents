# Prompt 1-1: `Ocu_Types.h` (HLD-MCAL — `Ocu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Ocu/inc/Ocu_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_OCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/ocu/database_ocu_autosar.xlsx`, `docs/system-analysis-design/ocu/`

## Requirements
Include `Std_Types.h` và `Ocu_Ipc_Types.h`. Khai báo `Ocu_ConfigType` (chứa con trỏ config IPC) và `Ocu_ModuleStateType` (`UNINIT`/`INIT`) cùng các enum/struct đặc tả R25-11 của `Ocu`.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Ocu_XXXXX`.
