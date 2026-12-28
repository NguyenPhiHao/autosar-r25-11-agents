# Prompt sinh file: `Port.c` (HLD-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/00_MCAL-HLD/Port/src/Port.c`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Port.h"`
- `#include "Port_VersionInfo.h"`
- `#include "Det.h"`
- `#include "Port_MemMap.h"`

## 3. Macros & Constants chính
- `PORT_VENDOR_ID_C` = `(0x0FU)`
- `PORT_MODULE_ID_C` = `(0x7CU)`
- `PORT_AR_RELEASE_MAJOR_VERSION_C` = `(0x04U)`
- `PORT_AR_RELEASE_MINOR_VERSION_C` = `(0x04U)`
- `PORT_AR_RELEASE_REVISION_VERSION_C` = `(0x00U)`
- `PORT_SW_MAJOR_VERSION_C` = `(0x01U)`
- `PORT_SW_MINOR_VERSION_C` = `(0x00U)`
- `PORT_SW_PATCH_VERSION_C` = `(0x00U)`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `static Std_ReturnType Port_ValidatePtrInit( uint8 para_CoreId_u8, const Port_ConfigType *para_Config_ptr );`
- `static Std_ReturnType Port_ValidateInitialized( uint8 ServiceID );`
- `static Std_ReturnType Port_ValidatePinId( Port_PinType PinID, uint8 ServiceID );`
- `void Port_Init( const Port_ConfigType *ConfigPtr );`
- `void Port_SetPinDirection( Port_PinType Pin, Port_PinDirectionType Direction );`
- `void Port_RefreshPortDirection( void );`
- `void Port_GetVersionInfo( Std_VersionInfoType *VersionInfo );`
- `void Port_SetPinMode( Port_PinType Pin, Port_PinModeType Mode );`
- `void Port_ResetPinMode( Port_PinType Pin );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Nâng cấp macro phiên bản `*_C` lên `25U, 11U, 0U` khớp `Port_VersionInfo.h`.
- Trong `Port_ValidatePtrInit`: kiểm tra `NULL_PTR == Local_ConfigPtr->CoreList_ptr` trước khi truy cập mảng, sửa cấu trúc `#if/#else` tránh lệch ngoặc.
- Sửa docblock của `Port_ValidateInitialized` và `Port_ValidatePinId` đúng `ServiceID` động và tên tham số thực tế.
- Khởi tạo tường minh `static const Port_ConfigType *s_ConfigPtr = NULL_PTR;`.
