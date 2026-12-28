# Prompt sinh file: `Port_Ipc.h` (IPC-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/01_MCAL_IPC/Port/include/Port_Ipc.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Port_Gpio_Ip.h"`
- `#include "Port_Ipc_Cfg.h"`
- `#include "Port_Cfg.h"`
- `#include "Std_Types.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- `PORT_IPC_SET_PIN_DIRECTION_API` = `PORT_SET_PIN_DIRECTION_API`
- `PORT_IPC_REFRESH_PORT_DIRECTION_API` = `PORT_REFRESH_PORT_DIRECTION_API`
- `PORT_IPC_SET_PIN_MODE_API` = `PORT_SET_PIN_MODE_API`
- `PORT_IPC_RESET_PIN_MODE_API` = `PORT_RESET_PIN_MODE_API`
- `PORT_GPIO_IPC_PROCESS_SUCCESS` = `PORT_GPIO_PROCESS_SUCCESS`
- `PORT_GPIO_IPC_INVALID_MODE` = `PORT_GPIO_INVALID_MODE`
- `PORT_GPIO_IPC_MODE_UNCHANGEABLE` = `PORT_GPIO_MODE_UNCHANGEABLE`
- `PORT_GPIO_IPC_DIRECTION_UNCHANGEABLE` = `PORT_GPIO_DIRECTION_UNCHANGEABLE`
- `PORT_GPIO_IPC_CONFIG` = `PORT_GPIO_CONFIG`
- `PORT_GPIO_IPC_INVALID_DIRECTION` = `PORT_GPIO_INVALID_DIRECTION`
- `PORT_GPIO_IPC_UNINIT` = `PORT_GPIO_UNINIT`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `void Port_Ipc_Init( const Port_Ipc_ConfigType *para_c_PortIpcConfig_ptr );`
- `uint8 Port_Ipc_SetPinDirection( uint8 IPC_Pin, uint8 IPC_Direction );`
- `void Port_Ipc_RefreshPortDirection( void );`
- `uint8 Port_Ipc_SetPinMode( uint8 para_Pin_u8, uint32 para_Mode_u32 );`
- `uint8 Port_Ipc_ReSetPinMode( uint8 Pin );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Rà soát phiên bản AUTOSAR R25-11 (`25U, 11U, 0U`), kiểm tra `NULL_PTR` và tuân thủ MISRA C:2012 không warning.
