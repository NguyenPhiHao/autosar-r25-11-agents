# Prompt 1-1: `Lin.c` (HLD-MCAL — `Lin` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Lin/src/Lin.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_LINDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `965-1015`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/lin/database_lin_autosar.xlsx`, `docs/system-analysis-design/lin/`

## Requirements
Cài đặt đầy đủ Public API của `Lin`: kiểm tra chéo version với `Lin_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_Lin` và gọi xuống `Lin_Ipc_*`.

## APIs bắt buộc
- `Lin_Init()`
- `Lin_CheckWakeup()`
- `Lin_GetVersionInfo()`
- `Lin_SendFrame()`
- `Lin_GoToSleep()`
- `Lin_GoToSleepInternal()`
- `Lin_Wakeup()`
- `Lin_WakeupInternal()`
- `Lin_GetStatus()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Lin_XXXXX`.
