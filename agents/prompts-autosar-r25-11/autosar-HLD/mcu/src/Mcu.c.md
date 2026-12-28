# Prompt 1-1: `Mcu.c` (HLD-MCAL — `Mcu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Mcu/src/Mcu.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_MCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `104-160`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/mcu/database_mcu_autosar.xlsx`, `docs/system-analysis-design/mcu/`

## Requirements
Cài đặt đầy đủ Public API của `Mcu`: kiểm tra chéo version với `Mcu_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_Mcu` và gọi xuống `Mcu_Ipc_*`.

## APIs bắt buộc
- `Mcu_Init()`
- `Mcu_InitRamSection()`
- `Mcu_InitClock()`
- `Mcu_DistributePllClock()`
- `Mcu_GetPllStatus()`
- `Mcu_GetResetReason()`
- `Mcu_GetResetRawValue()`
- `Mcu_PerformReset()`
- `Mcu_SetMode()`
- `Mcu_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Mcu_XXXXX`.
