# Prompt 1-1: `Spi.c` (HLD-MCAL — `Spi` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Spi/src/Spi.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_SPIHandlerDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `855-920`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/spi/database_spi_autosar.xlsx`, `docs/system-analysis-design/spi/`

## Requirements
Cài đặt đầy đủ Public API của `Spi`: kiểm tra chéo version với `Spi_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_Spi` và gọi xuống `Spi_Ipc_*`.

## APIs bắt buộc
- `Spi_Init()`
- `Spi_DeInit()`
- `Spi_WriteIB()`
- `Spi_AsyncTransmit()`
- `Spi_ReadIB()`
- `Spi_SetupEB()`
- `Spi_SyncTransmit()`
- `Spi_GetStatus()`
- `Spi_GetJobResult()`
- `Spi_GetSequenceResult()`
- `Spi_GetVersionInfo()`
- `Spi_Cancel()`
- `Spi_SetAsyncMode()`
- `Spi_MainFunction_Handling()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Spi_XXXXX`.
