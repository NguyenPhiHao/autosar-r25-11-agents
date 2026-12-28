# Prompt 1-1: `Fls.c` (HLD-MCAL — `Fls` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Fls/src/Fls.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_FlashDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `73-103`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/fls/database_fls_autosar.xlsx`, `docs/system-analysis-design/fls/`

## Requirements
Cài đặt đầy đủ Public API của `Fls`: kiểm tra chéo version với `Fls_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_Fls` và gọi xuống `Fls_Ipc_*`.

## APIs bắt buộc
- `Fls_Init()`
- `Fls_Erase()`
- `Fls_Write()`
- `Fls_Cancel()`
- `Fls_GetStatus()`
- `Fls_GetJobResult()`
- `Fls_MainFunction()`
- `Fls_Read()`
- `Fls_Compare()`
- `Fls_SetMode()`
- `Fls_BlankCheck()`
- `Fls_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Fls_XXXXX`.
