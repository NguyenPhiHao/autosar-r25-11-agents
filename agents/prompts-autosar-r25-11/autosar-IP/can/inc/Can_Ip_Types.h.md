# Prompt 1-1: `Can_Ip_Types.h` (IP-MCAL — `Can` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Can/inc/Can_Ip_Types.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_CANDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1075-1125`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/can/database_can_autosar.xlsx`, `docs/system-analysis-design/can/`

## Requirements
Khai báo `Can_Ip_ConfigType`, `Can_Ip_StatusType` và các struct cấu hình thanh ghi thuần phần cứng cho **CAN1 (master), CAN2 (slave)** (`volatile uint32`, hậu tố `U`/`UL`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Can_XXXXX`.
