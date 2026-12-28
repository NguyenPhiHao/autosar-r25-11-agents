# Prompt 1-1: `Ocu.c` (HLD-MCAL — `Ocu` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Ocu/src/Ocu.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_OCUDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `520-590`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/ocu/database_ocu_autosar.xlsx`, `docs/system-analysis-design/ocu/`

## Requirements
Cài đặt đầy đủ Public API của `Ocu`: kiểm tra chéo version với `Ocu_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_Ocu` và gọi xuống `Ocu_Ipc_*`.

## APIs bắt buộc
- `Ocu_Init()`
- `Ocu_DeInit()`
- `Ocu_StartChannel()`
- `Ocu_StopChannel()`
- `Ocu_SetPinState()`
- `Ocu_SetPinAction()`
- `Ocu_GetCounter()`
- `Ocu_SetAbsoluteThreshold()`
- `Ocu_SetRelativeThreshold()`
- `Ocu_DisableNotification()`
- `Ocu_EnableNotification()`
- `Ocu_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Ocu_XXXXX`.
