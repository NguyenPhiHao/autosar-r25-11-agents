# Prompt 1-1: `Can_VersionInfo.h` (HLD-MCAL — `Can` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Can/inc/Can_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_CANDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1075-1125`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/can/database_can_autosar.xlsx`, `docs/system-analysis-design/can/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `CAN_VENDOR_ID (0x0FU)`
- `CAN_MODULE_ID (80U)`
- `CAN_AR_RELEASE_MAJOR_VERSION (25U)`
- `CAN_AR_RELEASE_MINOR_VERSION (11U)`
- `CAN_AR_RELEASE_REVISION_VERSION (0U)`
- `CAN_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Can_XXXXX`.
