# Prompt sinh file: `Dio.c` (HLD-MCAL — Module `Dio` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/00_MCAL-HLD/Dio/src/Dio.c`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Dio_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Dio_XXXXX]` từ `agents/state/dio/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Dio.h"`
- `#include "Dio_VersionInfo.h"`
- `#include "Det.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- `DIO_VENDOR_ID_C` = `15U`
- `DIO_MODULE_ID_C` = `120U`
- `DIO_AR_RELEASE_MAJOR_VERSION_C` = `4U`
- `DIO_AR_RELEASE_MINOR_VERSION_C` = `4U`
- `DIO_AR_RELEASE_REVISION_VERSION_C` = `0U`
- `DIO_SW_MAJOR_VERSION_C` = `1U`
- `DIO_SW_MINOR_VERSION_C` = `0U`
- `DIO_SW_PATCH_VERSION_C` = `0U`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `Std_ReturnType Dio_PortCheck( Dio_PortType para_PortID );`
- `Dio_LevelType Dio_ReadChannel ( Dio_ChannelType ChannelId );`
- `void Dio_WriteChannel ( Dio_ChannelType ChannelId, Dio_LevelType Level );`
- `Dio_PortLevelType Dio_ReadPort ( Dio_PortType PortId );`
- `void Dio_WritePort ( Dio_PortType PortId, Dio_PortLevelType Level );`
- `Dio_PortLevelType Dio_ReadChannelGroup ( const Dio_ChannelGroupType * ChannelGroupIdPtr );`
- `void Dio_WriteChannelGroup ( const Dio_ChannelGroupType * ChannelGroupIdPtr, Dio_PortLevelType Level );`
- `void Dio_GetVersionInfo( Std_VersionInfoType *versioninfo );`
- `Dio_LevelType Dio_FlipChannel ( Dio_ChannelType ChannelId );`
- `void Dio_MaskedWritePort ( Dio_PortType PortId, Dio_PortLevelType Level, Dio_PortLevelType Mask );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Nâng cấp macro phiên bản `*_C` lên `25U, 11U, 0U` khớp `Dio_VersionInfo.h`.
- Đối chiếu toàn bộ DET error codes và hành vi `Dio_ReadChannel`, `Dio_WriteChannel`, `Dio_FlipChannel`, `Dio_MaskedWritePort` với `01_spec_r25_11.md`.
