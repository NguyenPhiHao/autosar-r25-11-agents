# Prompt 1-1: `I2c_Ip.c` (IP-MCAL — `I2c` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IP_MCAL/I2c/src/I2c_Ip.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_I2CDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `830-875`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/i2c/database_i2c_autosar.xlsx`, `docs/system-analysis-design/i2c/`

## Requirements
Cài đặt driver thanh ghi STM32F407VG cho **I2C1, I2C2, I2C3** (APB1 (I2C1EN..I2C3EN)). **CẤM** include `Det.h`/`Dem.h`, không dùng cấp phát động/đệ quy, có timeout hữu hạn cho mọi vòng lặp chờ cờ phần cứng.

## Lưu ý phần cứng STM32F407VG (RM0090 830-875)
- Đúng trình tự đọc SR1 rồi SR2 để xóa cờ ADDR; xử lý lỗi AF/BERR/ARLO/OVR và bus recovery khi SDA bị kẹt LOW.

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_I2c_XXXXX`.
