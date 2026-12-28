# Prompt 1-1: `Eth_VersionInfo.h` (HLD-MCAL — `Eth` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Eth/inc/Eth_VersionInfo.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_EthernetDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1130-1210`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/eth/database_eth_autosar.xlsx`, `docs/system-analysis-design/eth/`

## Requirements
Macro phiên bản bắt buộc AUTOSAR R25-11:
- `ETH_VENDOR_ID (0x0FU)`
- `ETH_MODULE_ID (88U)`
- `ETH_AR_RELEASE_MAJOR_VERSION (25U)`
- `ETH_AR_RELEASE_MINOR_VERSION (11U)`
- `ETH_AR_RELEASE_REVISION_VERSION (0U)`
- `ETH_SW_MAJOR/MINOR/PATCH_VERSION (1U/0U/0U)`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Eth_XXXXX`.
