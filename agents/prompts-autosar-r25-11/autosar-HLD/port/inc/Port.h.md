# Prompt sinh file: `Port.h` (HLD-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/00_MCAL-HLD/Port/include/Port.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Port_Ipc.h"`
- `#include "Port_Cfg.h"`
- `#include "Port_MemMap.h"`

## 3. Macros & Constants chính
- `PORT_INSTANCE_ID` = `( 0x00U )`
- `PORT_E_PARAM_PIN` = `( 0x0AU )`
- `PORT_E_DIRECTION_UNCHANGEABLE` = `( 0x0BU )`
- `PORT_E_INIT_FAILED` = `( 0x0CU )`
- `PORT_E_PARAM_INVALID_MODE` = `( 0x0DU )`
- `PORT_E_MODE_UNCHANGEABLE` = `( 0x0EU )`
- `PORT_E_UNINIT` = `( 0x0FU )`
- `PORT_E_PARAM_POINTER` = `( 0x10U )`
- `PORT_E_WRONG_CORE` = `( 0x11U )`
- `PORT_E_PARAM_INVALID_DIRECTION` = `( 0x12U )`
- `PORT_SID_INIT` = `( 0x00U )`
- `PORT_SID_SET_PIN_DIRECTION` = `( 0x01U )`
- `PORT_SID_REFRESH_PORT_DIRECTION` = `( 0x02U )`
- `PORT_SID_GET_VERSION_INFO` = `( 0x03U )`
- `PORT_SID_SET_PIN_MODE` = `( 0x04U )`
- `PORT_SID_RESET_PIN_MODE` = `( 0x05U )`

## 4. Kiểu dữ liệu (`typedef`)
- `Port_PinType`
- `Port_PinModeType`
- `Port_PinDirectionType`

## 5. Hàm cần cài đặt / khai báo
- `void Port_Init( const Port_ConfigType *ConfigPtr);`
- `void Port_SetPinDirection( Port_PinType Pin, Port_PinDirectionType Direction);`
- `void Port_RefreshPortDirection( void );`
- `void Port_GetVersionInfo( Std_VersionInfoType *VersionInfo );`
- `void Port_SetPinMode( Port_PinType Pin, Port_PinModeType Mode );`
- `void Port_ResetPinMode( Port_PinType Pin );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Bổ sung `#include "Std_Types.h"`, `#include "Port_VersionInfo.h"`, `#include "Port_Types.h"` để header tự đủ kiểu dữ liệu.
