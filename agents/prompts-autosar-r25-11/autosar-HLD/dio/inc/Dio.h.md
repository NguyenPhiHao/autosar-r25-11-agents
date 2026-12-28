# Prompt sinh file: `Dio.h` (HLD-MCAL — Module `Dio` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/00_MCAL-HLD/Dio/include/Dio.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Dio_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Dio_XXXXX]` từ `agents/state/dio/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Dio_Ipc.h"`
- `#include "Dio_Cfg.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- `DIO_E_PARAM_CONFIG` = `(uint8)(0xF0)`
- `DIO_E_PARAM_INVALID_CHANNEL_ID` = `(uint8)(0x0A)`
- `DIO_E_PARAM_INVALID_PORT_ID` = `(uint8)(0x14)`
- `DIO_E_PARAM_INVALID_GROUP_ID` = `(uint8)(0x1F)`
- `DIO_E_PARAM_POINTER` = `(uint8)(0x20)`
- `DIO_E_PARAM_LEVEL` = `(uint8)(0x21)`
- `DIO_SID_READCHANNEL` = `(uint8)(0x00)`
- `DIO_SID_WRITECHANNEL` = `(uint8)(0x01)`
- `DIO_SID_FLIPCHANNEL` = `(uint8)(0x11)`
- `DIO_SID_READPORT` = `(uint8)(0x02)`
- `DIO_SID_WRITEPORT` = `(uint8)(0x03)`
- `DIO_SID_READCHANNELGROUP` = `(uint8)(0x04)`
- `DIO_SID_WRITECHANNELGROUP` = `(uint8)(0x05)`
- `DIO_SID_GETVERSIONINFO` = `(uint8)(0x12)`
- `DIO_SID_MASKEDWRITEPORT` = `(uint8)(0x13)`
- `DIO_INSTANCE` = `((uint8)0x00)`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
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
- Rà soát phiên bản AUTOSAR R25-11 (`25U, 11U, 0U`), kiểm tra `NULL_PTR` và tuân thủ MISRA C:2012 không warning.
