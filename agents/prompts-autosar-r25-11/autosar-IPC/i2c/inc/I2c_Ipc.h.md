# Prompt 1-1: `I2c_Ipc.h` (IPC-MCAL — `I2c` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/IPC_MCAL/I2c/inc/I2c_Ipc.h`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_I2CDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `830-875`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/i2c/database_i2c_autosar.xlsx`, `docs/system-analysis-design/i2c/`

## Requirements
Khai báo hàm wrapper `I2c_Ipc_*` nối `HLD-MCAL` <-> `IP_MCAL` và mã trạng thái trả về (`I2C_IPC_OK`, mã lỗi map về DET). Include `I2c_Ip.h`, `Std_Types.h` (không dùng `StandardTypes.h`).

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_I2c_XXXXX`.
