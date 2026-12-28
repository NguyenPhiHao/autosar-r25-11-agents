# Prompt sinh file: `Port_Gpio_Ip.c` (IP-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/02_MCAL_IP/Port/src/Port_Gpio_Ip.c`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Port_Gpio_Ip.h"`
- `#include "Port_Gpio_Ip_VersionInfo.h"`
- `#include "SchM_Port.h"`
- `#include "Common.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- (Không có)

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `static uint8 Port_Gpio_Ip_ValidatePinMode( uint8 IP_PinID, uint32 IP_Mode );`
- `static uint8 Port_Gpio_Ip_ValidatePinDirection( uint8 IP_PinID, uint8 IP_Direction );`
- `static uint8 Port_Gpio_Ip_ValidateDirection( uint8 IP_Index );`
- `static uint8 Port_Gpio_Ip_ValidateMode( const Port_Gpio_Ip_PortPinType *c_para_PortPin_ptr, uint32 IP_Mode, uint8 IP_Index );`
- `static void Port_Gpio_Ip_SetInMode( uint32 IP_Mode, uint8 IP_Index, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr, uint32 para_PinInModeFunction_u32 );`
- `static void Port_Gpio_Ip_SetOutMode( uint32 IP_Mode, uint8 IP_Index, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr, uint32 para_PinOutModeFunction_u32 );`
- `static void Port_Gpio_Ip_RefreshPinInOut( uint8 IP_Index, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr );`
- `static void Port_Gpio_Ip_RefreshPinIn( uint8 IP_Index, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr );`
- `static void Port_Gpio_Ip_RefreshPinOut( uint8 IP_Index, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr );`
- `static void Port_Gpio_Ip_ChangeDirection( uint8 IP_Direction, uint8 IP_Index, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr );`
- `static void Port_Gpio_Ip_GpiInit( uint8 IP_Index, const Port_Gpio_Ip_PinSettingType *para_PinSetting_ptr, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr );`
- `static void Port_Gpio_Ip_GpoInit( uint8 IP_Index, const Port_Gpio_Ip_PinSettingType *para_PinSetting_ptr, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr );`
- `static void Port_Gpio_Ip_GpioInit( uint8 IP_Index, const Port_Gpio_Ip_PinSettingType *para_PinSetting_ptr, const Port_Gpio_Ip_PortPinType *para_PortPin_ptr );`
- `static uint8 Port_Gpio_Ip_CheckListPinInput( const Port_Gpio_Ip_PinListType *para_PinList_ptr, uint8 para_Pin_u8 );`
- `static uint32 Port_Gpio_Ip_GetAltFunction_By_ListMode( const Port_Gpio_Ip_PinInfoType *c_para_ALlModePinInfo_ptr, uint32 IP_Mode );`
- `static uint32 Port_Gpio_Ip_GetAltFunctionByListPinInput( const Port_Gpio_Ip_PinListType *para_PinList_ptr, uint8 para_Pin_u8 );`
- `uint8 Port_Gpio_Ip_Init( const Port_Gpio_Ip_ConfigType *c_para_IpConfig_ptr );`
- `uint8 Port_Gpio_Ip_SetPinDirection( uint8 IP_PinID, uint8 IP_Direction );`
- `uint8 Port_Gpio_Ip_RefreshPortDirection( void );`
- `uint8 Port_Gpio_Ip_SetPinMode( uint8 IP_PinID, uint32 IP_Mode );`
- `uint8 Port_Gpio_Ip_ReSetPinMode( uint8 IP_PinID );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Rà soát phiên bản AUTOSAR R25-11 (`25U, 11U, 0U`), kiểm tra `NULL_PTR` và tuân thủ MISRA C:2012 không warning.
