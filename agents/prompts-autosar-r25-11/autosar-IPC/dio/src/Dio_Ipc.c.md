# Prompt sinh file: `Dio_Ipc.c` (IPC-MCAL — Module `Dio` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/01_MCAL_IPC/Dio/src/Dio_Ipc.c`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Dio_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Dio_XXXXX]` từ `agents/state/dio/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "StandardTypes.h"`
- `#include "Dio_Types.h"`
- `#include "Dio_Ipc.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- (Không có)

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `Std_ReturnType Dio_Ipc_PortCheck( Dio_PortType Ipc_PortID );`
- `Dio_Ipc_LevelType_u8 Dio_Ipc_ReadChannel( Dio_Ipc_ChannelType_u16 para_ChannelId, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Ipc_WriteChannel( Dio_Ipc_ChannelType_u16 para_ChannelId_u16, Dio_Ipc_LevelType_u8 para_Level_u8 );`
- `Dio_Ipc_PortLevelType_u16 Dio_Ipc_ReadPort( Dio_Ipc_PortType_u8 para_PortId, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Ipc_WritePort( Dio_Ipc_PortType_u8 para_PortId_u8, Dio_Ipc_PortLevelType_u16 para_PortLevel_u16 );`
- `Dio_Ipc_PortLevelType_u16 Dio_Ipc_ReadChannelGroup( const Dio_Ipc_ChannelGroupType *c_ChannelGroupId_ptr, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Ipc_WriteChannelGroup( const Dio_Ipc_ChannelGroupType *c_ChannelGroupId_ptr , Dio_Ipc_PortLevelType_u16 para_Level_u16 );`
- `Dio_Ipc_LevelType_u8 Dio_Ipc_FlipChannel( Dio_Ipc_ChannelType_u16 para_ChannelId, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Ipc_MaskedWritePort ( Dio_Ipc_PortType_u8 para_PortId_u8, Dio_Ipc_PortLevelType_u16 para_Level_u16, Dio_Ipc_PortLevelType_u16 para_Mask_u16 );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Sửa lỗi include `#include "StandardTypes.h"` (sai tên file) thành `#include "Std_Types.h"`.
