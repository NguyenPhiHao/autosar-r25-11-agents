# Prompt sinh file: `Port_Gpio_Ip.h` (IP-MCAL — Module `Port` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/02_MCAL_IP/Port/include/Port_Gpio_Ip.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Port_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Port_XXXXX]` từ `agents/state/port/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- `#include "Port_Hw.h"`
- `#include "Port_Gpio_Ip_Cfg.h"`
- `#include "Port_Ipc.h"`
- `#include "Std_Types.h"`
- `#include "MemMap.h"`

## 3. Macros & Constants chính
- `PORT_GPIO_IP_SET_PIN_DIRECTION_API` = `PORT_IPC_SET_PIN_DIRECTION_API`
- `PORT_GPIO_IP_REFRESH_PORT_DIRECTION_API` = `PORT_IPC_REFRESH_PORT_DIRECTION_API`
- `PORT_GPIO_IP_SET_PIN_MODE_API` = `PORT_IPC_SET_PIN_MODE_API`
- `PORT_GPIO_IP_RESET_PIN_MODE_API` = `PORT_IPC_RESET_PIN_MODE_API`
- `PORT_GPIO_IP_PROCESS_SUCCESS` = `PORT_GPIO_IPC_PROCESS_SUCCESS`
- `PORT_GPIO_IP_INVALID_MODE` = `PORT_GPIO_IPC_INVALID_MODE`
- `PORT_GPIO_IP_MODE_UNCHANGEABLE` = `PORT_GPIO_IPC_MODE_UNCHANGEABLE`
- `PORT_GPIO_IP_DIRECTION_UNCHANGEABLE` = `PORT_GPIO_IPC_DIRECTION_UNCHANGEABLE`
- `PORT_GPIO_IP_CONFIG` = `PORT_GPIO_IPC_CONFIG`
- `PORT_GPIO_IP_INVALID_DIRECTION` = `PORT_GPIO_IPC_INVALID_DIRECTION`
- `PORT_GPIO_IP_UNINIT` = `PORT_GPIO_IPC_UNINIT`
- `PORT_GPIO_IP_PIN_IN` = `(0U)`
- `PORT_GPIO_IP_PIN_OUT` = `(1U)`
- `PORT_GPIO_IP_PIN_INOUT` = `(2U)`
- `PORT_GPIO_IP_PIN_OUT_OFF` = `(0U)`
- `PORT_GPIO_IP_PIN_OUT_ON` = `(1U)`
- `PORT_GPIO_IP_PIN_OUT_LOW` = `(0U)`
- `PORT_GPIO_IP_PIN_OUT_HIGH` = `(1U)`
- `PORT_GPIO_IP_PIN_OUT_TYPE_PP` = `(0U)`
- `PORT_GPIO_IP_PIN_OUT_TYPE_OD` = `(1U)`
- `PORT_GPIO_IP_PIN_PULL_OFF` = `(0U)`
- `PORT_GPIO_IP_PIN_PULLUP_ON` = `(1U)`
- `PORT_GPIO_IP_PIN_PULLDN_ON` = `(2U)`
- `PORT_GPIO_IP_PIN_OUT_SPEED_LOW` = `(0U)`
- `PORT_GPIO_IP_PIN_OUT_SPEED_MEDIUM` = `(1U)`
- `PORT_GPIO_IP_PIN_OUT_SPEED_FAST` = `(2U)`
- `PORT_GPIO_IP_PIN_OUT_SPEED_HIGH` = `(3U)`
- `PORT_GPIO_IP_PIN_IN_OFF` = `(0U)`
- `PORT_GPIO_IP_PIN_IN_ON` = `(1U)`
- `PORT_GPIO_IP_PIN_LATCH_OFF` = `(0U)`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- `uint8 Port_Gpio_Ip_Init( const Port_Gpio_Ip_ConfigType *c_para_IpConfig_ptr );`
- `uint8 Port_Gpio_Ip_SetPinDirection( uint8 IP_PinID, uint8 IP_Direction );`
- `uint8 Port_Gpio_Ip_RefreshPortDirection(void);`
- `uint8 Port_Gpio_Ip_SetPinMode( uint8 IP_PinID, uint32 IP_Mode );`
- `uint8 Port_Gpio_Ip_ReSetPinMode( uint8 IP_PinID );`

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Gỡ phụ thuộc ngược `#include "Port_Ipc.h"` để đảm bảo cách ly 3 tầng (tầng `IP` không được phụ thuộc ngược lên tầng `IPC`).
