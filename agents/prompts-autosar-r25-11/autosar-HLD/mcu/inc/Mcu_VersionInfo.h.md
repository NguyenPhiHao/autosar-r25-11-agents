# Prompt 1-1: `Mcu_VersionInfo.h` (HLD-MCAL — `Mcu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Mcu/inc/Mcu_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_MCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `104-160`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/mcu/database_mcu_autosar.xlsx`, `docs/system-analysis-design/mcu/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `MCU_VENDOR_ID (0x0FU)`
- `MCU_MODULE_ID (101U)`
- `MCU_AR_RELEASE_MAJOR_VERSION (25U)`
- `MCU_AR_RELEASE_MINOR_VERSION (11U)`
- `MCU_AR_RELEASE_REVISION_VERSION (0U)`
- `MCU_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Mcu_XXXXX`.
