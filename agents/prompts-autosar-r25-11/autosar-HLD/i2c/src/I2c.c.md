# Prompt 1-1: `I2c.c` (HLD-MCAL — `I2c` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/I2c/src/I2c.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_I2CDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `830-875`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/i2c/database_i2c_autosar.xlsx`, `docs/system-analysis-design/i2c/`

## Requirements
Cài đặt đầy đủ Public API của `I2c`: kiểm tra chéo version với `I2c_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_I2c` và gọi xuống `I2c_Ipc_*`.

## APIs bắt buộc
- `I2c_Init()`
- `I2c_DeInit()`
- `I2c_SyncTransmit()`
- `I2c_AsyncTransmit()`
- `I2c_GetStatus()`
- `I2c_GetVersionInfo()`
- `I2c_MainFunction()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_I2c_XXXXX`.
