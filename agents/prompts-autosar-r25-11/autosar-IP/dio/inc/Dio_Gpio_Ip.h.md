# Prompt sinh file: `Dio_Gpio_Ip.h` (IP-MCAL — Module `Dio` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/02_MCAL_IP/Dio/include/Dio_Gpio_Ip.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Dio_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Dio_XXXXX]` từ `agents/state/dio/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Port_Hw.h"`
- `#include "Dio_Gpio_Ip_Cfg.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- `DIO_GPIO_IP_PROCESS_SUCCESS` = `(uint8)(0x00U)`
- `DIO_GPIO_IP_E_PARAM_CONFIG` = `(uint8)(0xF0)`
- `DIO_GPIO_IP_E_PARAM_INVALID_CHANNEL_ID` = `(uint8)(0x0A)`
- `DIO_GPIO_IP_E_PARAM_INVALID_PORT_ID` = `(uint8)(0x14)`
- `DIO_GPIO_IP_E_PARAM_INVALID_GROUP_ID` = `(uint8)(0x1F)`
- `DIO_GPIO_IP_E_PARAM_POINTER` = `(uint8)(0x20)`
- `DIO_GPIO_IP_E_PARAM_LEVEL` = `(uint8)(0x21)`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `Dio_Gpio_Ip_LevelType_u8 Dio_Gpio_Ip_ReadChannel( Dio_Gpio_Ip_ChannelType_u16 para_ChannelId, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Gpio_Ip_WriteChannel( Dio_Gpio_Ip_ChannelType_u16 para_ChannelId_u16, Dio_Gpio_Ip_LevelType_u8 para_Level_u8 );`
- `Dio_Gpio_Ip_PortLevelType_u16 Dio_Gpio_Ip_ReadPort( Dio_Gpio_Ip_PortType_u8 para_PortId, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Gpio_Ip_WritePort( Dio_Gpio_Ip_PortType_u8 para_PortId_u8, Dio_Gpio_Ip_PortLevelType_u16 para_PortLevel_u16 );`
- `Dio_Gpio_Ip_PortLevelType_u16 Dio_Gpio_Ip_ReadChannelGroup( const Dio_Gpio_Ip_ChannelGroupType *c_ChannelGroupId_ptr, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Gpio_Ip_WriteChannelGroup( const Dio_Gpio_Ip_ChannelGroupType *c_ChannelGroupId_ptr , Dio_Gpio_Ip_PortLevelType_u16 para_Level_u16 );`
- `Dio_Gpio_Ip_LevelType_u8 Dio_Gpio_Ip_FlipChannel( Dio_Gpio_Ip_ChannelType_u16 para_ChannelId, uint8 *para_ErrorCode_ptr );`
- `uint8 Dio_Gpio_Ip_MaskedWritePort ( Dio_Gpio_Ip_PortType_u8 para_PortId_u8, Dio_Gpio_Ip_PortLevelType_u16 para_Level_u16, Dio_Gpio_Ip_PortLevelType_u16 para_Mask_u16 );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Rà soát phiên bản AUTOSAR R25-11 (`25U, 11U, 0U`), kiểm tra `NULL_PTR` và tuân thủ MISRA C:2012 không warning.
