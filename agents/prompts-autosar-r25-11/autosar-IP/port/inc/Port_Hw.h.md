# Prompt sinh file: `Port_Hw.h` (IP-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/02_MCAL_IP/Port/Hw/include/Port_Hw.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "STM32F4.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- `PORT_PIN_NUM_MAX` = `(16U)`
- `PORT_PIN_00` = `(0U)`
- `PORT_PIN_01` = `(1U)`
- `PORT_PIN_02` = `(2U)`
- `PORT_PIN_03` = `(3U)`
- `PORT_PIN_04` = `(4U)`
- `PORT_PIN_05` = `(5U)`
- `PORT_PIN_06` = `(6U)`
- `PORT_PIN_07` = `(7U)`
- `PORT_PIN_08` = `(8U)`
- `PORT_PIN_09` = `(9U)`
- `PORT_PIN_10` = `(10U)`
- `PORT_PIN_11` = `(11U)`
- `PORT_PIN_12` = `(12U)`
- `PORT_PIN_13` = `(13U)`
- `PORT_PIN_14` = `(14U)`
- `PORT_PIN_15` = `(15U)`
- `PORT_PIN_ALL` = `(0xFFFFU)`
- `PORT_GROUP_A` = `(0U)`
- `PORT_GROUP_B` = `(1U)`
- `PORT_GROUP_C` = `(2U)`
- `PORT_GROUP_D` = `(3U)`
- `PORT_GROUP_E` = `(4U)`
- `PORT_GROUP_F` = `(5U)`
- `PORT_GROUP_G` = `(6U)`
- `PORT_GROUP_I` = `(8U)`
- `PORT_FUNC_ALT15` = `(uint32)(15UL)`
- `PORT_FUNC_ALT14` = `(uint32)(14UL)`
- `PORT_FUNC_ALT13` = `(uint32)(13UL)`
- `PORT_FUNC_ALT12` = `(uint32)(12UL)`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `void Port_Hw_SettingSpeed( uint8 para_Port_u8, uint16 para_Pin_u16, uint32 para_Speed_u32 );`
- `void Port_Hw_SettingPUPD( uint8 para_Port_u8, uint16 para_Pin_u16, uint32 para_PUPD_u32 );`
- `void Port_Hw_SettingOpenType( uint8 para_Port_u8, uint16 para_Pin_u16, uint32 para_OpenDrain_u32 );`
- `void Port_Hw_Setting_ExternalInterrupt( uint8 para_Port_u8, uint16 para_Pin_u16, uint8 para_RSFL_u8 );`
- `void Port_Hw_EnableLatch( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_DisableLatch( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_InitUnusedPin( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_SettingAltFunction( uint8 para_Port_u8, uint16 para_Pin_u16, uint32 para_AltFunction_Number_u32 );`
- `void Port_Hw_ControlPeripheralClock( uint8 para_Port_u8, uint8 para_Control_u8 );`
- `void Port_Hw_ClearAltFunction( uint8 para_Port_u8, uint16 para_Pin_u16, uint32 para_AltFunction_Number_u32 );`
- `void Port_Hw_DisableOutputDir( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_SetPin( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_ResetPin( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_TogglePin( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_EnableClockPort( uint8 para_Port_u8 );`
- `void Port_Hw_DisableClockPort( uint8 para_Port_u8 );`
- `boolean Port_Hw_ReadInputPin( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `uint16 Port_Hw_ReadInputPort( uint8 para_Port_u8 );`
- `boolean Port_Hw_ReadOutputPin( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `uint8 Port_Hw_ReadDir( uint8 para_Port_u8, uint16 para_Pin_u16 );`
- `void Port_Hw_WritePort( uint8 para_Port_u8, uint16 para_PortValue_u16 );`
- `void Port_Hw_IRQHandling( uint16 para_Pin_u16 );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Rà soát phiên bản AUTOSAR R25-11 (`25U, 11U, 0U`), kiểm tra `NULL_PTR` và tuân thủ MISRA C:2012 không warning.
