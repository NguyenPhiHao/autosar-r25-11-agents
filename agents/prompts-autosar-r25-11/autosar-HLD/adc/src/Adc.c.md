# Prompt 1-1: `Adc.c` (HLD-MCAL — `Adc` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/HLD-MCAL/Adc/src/Adc.c`

## Source References
- SWS PDF: `AUTOSAR_CP_SWS_ADCDriver.pdf` (AUTOSAR Classic R25-11 / `25.11.0`)
- Hardware: `STM32F407VG` (`rm0090.pdf` trang `385-430`, `STM32F407.svd`)
- Database & Design: `docs/database_autosar/adc/database_adc_autosar.xlsx`, `docs/system-analysis-design/adc/`

## Requirements
Cài đặt đầy đủ Public API của `Adc`: kiểm tra chéo version với `Adc_VersionInfo.h`, biến `static` khởi tạo rõ (`NULL_PTR` / `UNINIT`), hàm `static` kiểm tra DET đúng thứ tự đặc tả (Uninit → NullPtr → Invalid ID/Param → State), bảo vệ critical section bằng `SchM_Adc` và gọi xuống `Adc_Ipc_*`.

## APIs bắt buộc
- `Adc_Init()`
- `Adc_DeInit()`
- `Adc_SetupResultBuffer()`
- `Adc_StartGroupConversion()`
- `Adc_StopGroupConversion()`
- `Adc_ReadGroup()`
- `Adc_EnableHardwareTrigger()`
- `Adc_DisableHardwareTrigger()`
- `Adc_EnableGroupNotification()`
- `Adc_DisableGroupNotification()`
- `Adc_GetGroupStatus()`
- `Adc_GetVersionInfo()`

## Compliance
- MISRA C:2012, hậu tố `U`/`UL`, đủ `else`/`default:`, kiểm tra `NULL_PTR`, comment `@implements SWS_Adc_XXXXX`.
