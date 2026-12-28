# Prompt 1-1: `Can_Ip.c` (IP-MCAL — `Can` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/Can/src/Can_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_CANDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `1075-1125`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/can/database_can_autosar.xlsx`, `docs/system-analysis-design/can/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **CAN1 (master), CAN2 (slave)** (APB1 (CAN1EN, CAN2EN)). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 1075-1125)
- CAN2 dùng chung filter bank với CAN1 nên PHẢI bật clock CAN1 trước. Quản lý 3 TX Mailbox và 2 RX FIFO (FIFO0/FIFO1), xử lý Bus-Off recovery.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Can_XXXXX`.
