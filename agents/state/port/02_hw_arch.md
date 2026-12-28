# THIẾT KẾ KIẾN TRÚC 3 TẦNG MCAL & HARDWARE MAPPER: PORT DRIVER (STM32F407VG)

---

## 1. DANH SÁCH FILE & ĐƯỜNG DẪN TRONG MONOREPO

| Đường dẫn tương đối | Tầng MCAL | Vai trò & Trách nhiệm | Hướng `#include` (Dependencies) |
| :--- | :--- | :--- | :--- |
| `STM32F407VG/MCAL/IP_MCAL/Port/inc/Port_Ip_Types.h` | `IP_MCAL` | Định nghĩa kiểu dữ liệu thuần phần cứng (Register offsets, Low-level enums/structs). Không phụ thuộc AUTOSAR BSW. | `Std_Types.h` |
| `STM32F407VG/MCAL/IP_MCAL/Port/inc/Port_Ip.h` | `IP_MCAL` | Khai báo API driver mức IP (truy cập trực tiếp thanh ghi GPIO/RCC của STM32F407VG). | `Port_Ip_Types.h`, `Std_Types.h` |
| `STM32F407VG/MCAL/IP_MCAL/Port/src/Port_Ip.c` | `IP_MCAL` | Thực thi các hàm cấu hình thanh ghi GPIO (MODER, OTYPER, OSPEEDR, PUPDR, BSRR, AFRL/AFRH). | `Port_Ip.h` |
| `STM32F407VG/MCAL/IPC_MCAL/Port/inc/Port_Ipc.h` | `IPC_MCAL` | Khai báo các hàm wrapper cầu nối giữa cấu trúc cấu hình AUTOSAR HLD và các tham số của `IP_MCAL`. | `Port_Types.h`, `Port_Ip_Types.h` |
| `STM32F407VG/MCAL/IPC_MCAL/Port/src/Port_Ipc.c` | `IPC_MCAL` | Chuyển đổi dữ liệu cấu hình Post-Build/Link-Time AUTOSAR sang tham số `IP_MCAL` và gọi xuống `Port_Ip_*`. | `Port_Ipc.h`, `Port_Ip.h`, `Port_Cfg.h` |
| `STM32F407VG/MCAL/HLD-MCAL/Port/inc/Port.h` | `HLD-MCAL` | Header chính public của AUTOSAR Port Driver. Khai báo 100% SWS Public APIs, Version Info, Service IDs. | `Std_Types.h`, `Port_Cfg.h`, `Port_Types.h` |
| `STM32F407VG/MCAL/HLD-MCAL/Port/inc/Port_Types.h` | `HLD-MCAL` | Định nghĩa các kiểu dữ liệuAUTOSAR chuẩn SWS (`Port_PinType`, `Port_PinDirectionType`, `Port_PinModeType`, `Port_ConfigType`). | `Std_Types.h` |
| `STM32F407VG/MCAL/HLD-MCAL/Port/src/Port.c` | `HLD-MCAL` | Triển khai logic AUTOSAR HLD: Kiểm tra DET error, quản lý State machine (`PORT_UNINIT`/`PORT_INIT`), Critical section (`SchM_Port.h`), gọi `IPC_MCAL`. | `Port.h`, `Port_Ipc.h`, `Det.h`, `SchM_Port.h` |
| `STM32F407VG/Config/Port/inc/Port_Cfg.h` | `Config` | File cấu hình Pre-Compile (bật/tắt API switches: `PORT_DEV_ERROR_DETECT`, `PORT_SET_PIN_DIRECTION_API`, Symbolic Names). | `Std_Types.h` |
| `STM32F407VG/Config/Port/inc/Port_PBcfg.h` | `Config` | Declaration cho dữ liệu cấu hình Post-Build/Link-Time (`extern const Port_ConfigType Port_Config;`). | `Port_Types.h` |
| `STM32F407VG/Config/Port/src/Port_PBcfg.c` | `Config` | Định nghĩa mảng cấu hình chân Post-Build/Link-Time chi tiết cho vi điều khiển STM32F407VG. | `Port_PBcfg.h`, `Port_Cfg.h` |

---

## 2. BẢNG ÁNH XẠ PHẦN CỨNG STM32F407VG (REGISTER MAP)

### 2.1 Peripheral Instances & Base Addresses
Theo tài liệu **RM0090 Section 2.3 & Section 8**:
- **AHB1 Peripheral Base Address:** `0x40020000`
- **GPIOA Base Address:** `0x40020000`
- **GPIOB Base Address:** `0x40020400`
- **GPIOC Base Address:** `0x40020800`
- **GPIOD Base Address:** `0x40020C00`
- **GPIOE Base Address:** `0x40021000`
- **GPIOF Base Address:** `0x40021400`
- **GPIOG Base Address:** `0x40021800`
- **GPIOH Base Address:** `0x40021C00`
- **GPIOI Base Address:** `0x40022000`

### 2.2 RCC Clock Enable Register & Bit Positions
- **RCC Base Address:** `0x40023800`
- **RCC_AHB1ENR Offset:** `0x30` (Địa chỉ tuyệt đối: `0x40023830`)
- **Bit Mapping cho GPIO Clocks:**
  - Bit 0: `GPIOAEN` (1: Bật clock GPIOA)
  - Bit 1: `GPIOBEN` (1: Bật clock GPIOB)
  - Bit 2: `GPIOCEN` (1: Bật clock GPIOC)
  - Bit 3: `GPIODEN` (1: Bật clock GPIOD)
  - Bit 4: `GPIOEEN` (1: Bật clock GPIOE)
  - Bit 5: `GPIOFEN` (1: Bật clock GPIOF)
  - Bit 6: `GPIOGEN` (1: Bật clock GPIOG)
  - Bit 7: `GPIOHEN` (1: Bật clock GPIOH)
  - Bit 8: `GPIOIEN` (1: Bật clock GPIOI)

### 2.3 Bảng Thanh Ghi Chi Tiết (Per-GPIO Instance Offset)

| Register Name | Offset | Access | Bitfields | Reset Value | Lưu ý phần cứng (RM0090 / SVD) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GPIOx_MODER` | `0x00` | R/W | `MODERy[1:0]` (y=0..15)<br>`00`: Input, `01`: Output, `10`: AF, `11`: Analog | GPIOA: `0xA8000000`<br>GPIOB: `0x00000280`<br>Các Port khác: `0x00000000` | 2 bit/pin. Cần ghi atomically/protected để không làm hỏng cấu hình chân kế bên. |
| `GPIOx_OTYPER` | `0x04` | R/W | `OTy` (y=0..15)<br>`0`: Push-Pull, `1`: Open-Drain | `0x00000000` | 1 bit/pin. Bit 16..31 là Reserved. |
| `GPIOx_OSPEEDR` | `0x08` | R/W | `OSPEEDRy[1:0]` (y=0..15)<br>`00`: Low, `01`: Medium, `10`: High, `11`: Very High | GPIOA: `0x0C000000`<br>GPIOB: `0x000000C0`<br>Các Port khác: `0x00000000` | 2 bit/pin. Điều khiển tốc độ chuyển đổi trạng thái I/O. |
| `GPIOx_PUPDR` | `0x0C` | R/W | `PUPDRy[1:0]` (y=0..15)<br>`00`: No Pull, `01`: Pull-Up, `10`: Pull-Down, `11`: Reserved | GPIOA: `0x64000000`<br>GPIOB: `0x00000100`<br>Các Port khác: `0x00000000` | 2 bit/pin. Cấu hình trở kéo nội. |
| `GPIOx_IDR` | `0x10` | R | `IDRy` (y=0..15) | `0x0000XXXX` | Read-only 16-bit data input. Đọc giá trị trên chân I/O thực tế. |
| `GPIOx_ODR` | `0x14` | R/W | `ODRy` (y=0..15) | `0x00000000` | Output Data Latch. AUTOSAR yêu cầu ghi mức logic ban đầu vào thanh ghi này **trước** khi đổi MODER sang Output (`[SWS_Port_00055]`). |
| `GPIOx_BSRR` | `0x18` | W | `BSy` [15:0]: Set bit y<br>`BRy` [31:16]: Reset bit y | `0x00000000` | Thao tác ghi Bit-set / Bit-reset **nguyên tử** (Atomic) 1-cycle không cần khóa ngắt. BS có độ ưu tiên cao hơn BR nếu cùng ghi 1. |
| `GPIOx_LCKR` | `0x1C` | R/W | `LCKx` [15:0], `LCKK` [16] | `0x00000000` | Cơ chế Lock cấu hình chân (yêu cầu chuỗi ghi đặc thù 32-bit). |
| `GPIOx_AFRL` | `0x20` | R/W | `AFSELy[3:0]` (y=0..7)<br>Giá trị `0x0` .. `0xF` (AF0..AF15) | `0x00000000` | Chọn Alternate Function cho các chân từ Pin 0 đến Pin 7 (4 bit/pin). |
| `GPIOx_AFRH` | `0x24` | R/W | `AFSELy[3:0]` (y=8..15)<br>Giá trị `0x0` .. `0xF` (AF0..AF15) | `0x00000000` | Chọn Alternate Function cho các chân từ Pin 8 đến Pin 15 (4 bit/pin). |

---

## 3. THIẾT KẾ PHÂN TÁCH 3 TẦNG MCAL

```
+---------------------------------------------------------------------------------+
|                                 HLD-MCAL Layer                                  |
|   (Port.c / Port.h / Port_Types.h / Port_Cfg.h)                                 |
|   - AUTOSAR SWS Standard Compliance & Public APIs                               |
|   - DET Error Checks (PORT_E_UNINIT, PORT_E_PARAM_PIN, etc.)                    |
|   - Driver State Machine (PORT_UNINIT / PORT_INIT)                              |
|   - Critical Section Protection (SchM_Enter_Port / SchM_Exit_Port)              |
+---------------------------------------------------------------------------------+
                                       |
                                       v
+---------------------------------------------------------------------------------+
|                                 IPC-MCAL Layer                                  |
|   (Port_Ipc.c / Port_Ipc.h)                                                     |
|   - Config Unpacker & AUTOSAR-to-Hardware Parameter Translator                  |
|   - Maps PortPinId (0..143) to (PortIndex, PinIndex)                            |
|   - Handles Refresh logic for fixed vs changeable pins                          |
+---------------------------------------------------------------------------------+
                                       |
                                       v
+---------------------------------------------------------------------------------+
|                                  IP-MCAL Layer                                  |
|   (Port_Ip.c / Port_Ip.h / Port_Ip_Types.h)                                     |
|   - Direct Hardware Access (STM32F407VG Registers: MODER, ODR, BSRR, AFRL/H)    |
|   - RCC AHB1 Clock Enabling                                                     |
|   - Strict Bit-Masking & Hardware-Atomic Bit Operations                         |
+---------------------------------------------------------------------------------+
```

### 3.1 Tầng 1 — `IP_MCAL` (Hardware Driver Direct Access)
Không phụ thuộc bất kỳ AUTOSAR BSW header nào trừ `Std_Types.h`.

#### Structure & Types (`Port_Ip_Types.h`):
```c
typedef enum {
    PORT_IP_PORT_A = 0U,
    PORT_IP_PORT_B = 1U,
    PORT_IP_PORT_C = 2U,
    PORT_IP_PORT_D = 3U,
    PORT_IP_PORT_E = 4U,
    PORT_IP_PORT_F = 5U,
    PORT_IP_PORT_G = 6U,
    PORT_IP_PORT_H = 7U,
    PORT_IP_PORT_I = 8U,
    PORT_IP_PORT_MAX = 9U
} Port_Ip_PortType;

typedef enum {
    PORT_IP_MODE_INPUT       = 0x00U, /* GPIO MODER = 00 */
    PORT_IP_MODE_OUTPUT_PP   = 0x01U, /* GPIO MODER = 01, OTYPER = 0 */
    PORT_IP_MODE_OUTPUT_OD   = 0x05U, /* GPIO MODER = 01, OTYPER = 1 */
    PORT_IP_MODE_AF_PP       = 0x02U, /* GPIO MODER = 10, OTYPER = 0 */
    PORT_IP_MODE_AF_OD       = 0x06U, /* GPIO MODER = 10, OTYPER = 1 */
    PORT_IP_MODE_ANALOG      = 0x03U  /* GPIO MODER = 11 */
} Port_Ip_ModeType;

typedef enum {
    PORT_IP_PULL_NONE = 0x00U,
    PORT_IP_PULL_UP   = 0x01U,
    PORT_IP_PULL_DOWN = 0x02U
} Port_Ip_PullType;

typedef enum {
    PORT_IP_SPEED_LOW       = 0x00U,
    PORT_IP_SPEED_MEDIUM    = 0x01U,
    PORT_IP_SPEED_HIGH      = 0x02U,
    PORT_IP_SPEED_VERY_HIGH = 0x03U
} Port_Ip_SpeedType;

typedef struct {
    Port_Ip_PortType Port;
    uint8 Pin;              /* 0 .. 15 */
    Port_Ip_ModeType Mode;
    Port_Ip_PullType Pull;
    Port_Ip_SpeedType Speed;
    uint8 AlternateFunction;/* 0 .. 15 (AF0..AF15) */
    uint8 InitLevel;        /* 0 = Low, 1 = High */
} Port_Ip_PinConfigType;
```

#### Low-Level Functions (`Port_Ip.h`):
```c
void Port_Ip_EnablePortClock(Port_Ip_PortType Port);
void Port_Ip_InitPin(const Port_Ip_PinConfigType* PinConfig);
void Port_Ip_SetPinDirection(Port_Ip_PortType Port, uint8 Pin, Port_Ip_ModeType Mode);
void Port_Ip_SetPinMode(Port_Ip_PortType Port, uint8 Pin, Port_Ip_ModeType Mode, uint8 AF);
void Port_Ip_WritePinValue(Port_Ip_PortType Port, uint8 Pin, uint8 Value);
```

---

### 3.2 Tầng 2 — `IPC_MCAL` (Configuration & Interface Converter)

#### Public Functions (`Port_Ipc.h`):
```c
void Port_Ipc_Init(const Port_ConfigType* ConfigPtr);
void Port_Ipc_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction);
void Port_Ipc_RefreshPortDirection(const Port_ConfigType* ConfigPtr);
void Port_Ipc_SetPinMode(Port_PinType Pin, Port_PinModeType Mode);
```

#### Mapping Logic (`Port_Ipc.c` internal):
- **Pin ID Unpacking Algorithm:**
  ```c
  /* STM32F407VG có tối đa 9 Ports (A..I), mỗi Port 16 pins -> Mã hoá Pin ID: 0x00 .. 0x8F */
  #define PORT_IPC_GET_PORT_FROM_PIN_ID(PinId)   ((Port_Ip_PortType)((PinId) >> 4U))
  #define PORT_IPC_GET_PIN_NUM_FROM_PIN_ID(PinId)  ((uint8)((PinId) & 0x0FU))
  ```

---

### 3.3 Tầng 3 — `HLD-MCAL` (AUTOSAR Standard Public APIs)

#### State Machine & Global Variables (`Port.c`):
```c
typedef enum {
    PORT_STATE_UNINIT = 0x00U,
    PORT_STATE_INIT   = 0x01U
} Port_DriverStateType;

static Port_DriverStateType Port_DriverState = PORT_STATE_UNINIT;
static const Port_ConfigType* Port_CurrentConfigPtr = NULL_PTR;
```

#### Public Header Definitions (`Port.h`):
```c
#define PORT_VENDOR_ID                     (0xFFFFU) /* Vendor-specific ID */
#define PORT_MODULE_ID                     (124U)    /* [MISSING_IN_CONTEXT: Module ID của Port Module (SWS R25-11 trích đoạn chỉ ghi Document Identification No 40, tiêu chuẩn AUTOSAR BSW Module ID mặc định là 124)] */

#define PORT_AR_RELEASE_MAJOR_VERSION      (25U)
#define PORT_AR_RELEASE_MINOR_VERSION      (11U)
#define PORT_AR_RELEASE_REVISION_VERSION   (0U)

#define PORT_SW_MAJOR_VERSION              (1U)
#define PORT_SW_MINOR_VERSION              (0U)
#define PORT_SW_PATCH_VERSION              (0U)

/* API Service IDs */
#define PORT_INIT_API_ID                   ((uint8)0x00U)
#define PORT_SET_PIN_DIRECTION_API_ID      ((uint8)0x01U)
#define PORT_REFRESH_PORT_DIR_API_ID       ((uint8)0x02U)
#define PORT_GET_VERSION_INFO_API_ID       ((uint8)0x03U)
#define PORT_SET_PIN_MODE_API_ID           ((uint8)0x04U)

/* DET Error Codes (SWS Chapter 7.1) */
#define PORT_E_PARAM_PIN                   ((uint8)0x0AU)
#define PORT_E_DIRECTION_UNCHANGEABLE      ((uint8)0x0BU)
#define PORT_E_INIT_FAILED                 ((uint8)0x0CU)
#define PORT_E_PARAM_INVALID_MODE          ((uint8)0x0DU)
#define PORT_E_MODE_UNCHANGEABLE           ((uint8)0x0EU)
#define PORT_E_UNINIT                      ((uint8)0x0FU)
#define PORT_E_PARAM_POINTER               ((uint8)0x10U)

/* Function Prototypes */
void Port_Init(const Port_ConfigType* ConfigPtr);

#if (PORT_SET_PIN_DIRECTION_API == STD_ON)
void Port_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction);
#endif

void Port_RefreshPortDirection(void);

#if (PORT_VERSION_INFO_API == STD_ON)
void Port_GetVersionInfo(Std_VersionInfoType* versioninfo);
#endif

#if (PORT_SET_PIN_MODE_API == STD_ON)
void Port_SetPinMode(Port_PinType Pin, Port_PinModeType Mode);
#endif
```

#### Critical Section Usage:
Tất cả các thao tác ghi thanh ghi nhiều bit như `MODER`, `PUPDR`, `AFRL/AFRH` tại tầng `HLD` phải được bọc trong cặp macro của BSW Scheduler:
```c
SchM_Enter_Port_PORT_EXCLUSIVE_AREA_00();
/* Gọi IPC_MCAL thực thi ghi thanh ghi */
SchM_Exit_Port_PORT_EXCLUSIVE_AREA_00();
```

---

## 4. MA TRẬN ÁNH XẠ SWS → KIẾN TRÚC

| SWS ID | Tầng xử lý | Tên hàm / Thành phần mục tiêu | Ghi chú cài đặt & Quy trình điều hướng |
| :--- | :--- | :--- | :--- |
| `[SWS_Port_00140]` `[SWS_Port_00001]` `[SWS_Port_00002]` `[SWS_Port_00055]` | `HLD` → `IPC` → `IP` | `Port_Init()` → `Port_Ipc_Init()` → `Port_Ip_InitPin()` | - `HLD`: Báo lỗi `PORT_E_INIT_FAILED` nếu `ConfigPtr == NULL_PTR` trong Variant PB.<br>- `IP`: Ghi giá trị `InitLevel` vào thanh ghi `ODR` trước khi đổi `MODER` sang Output để chống gai điện áp (`[SWS_Port_00055]`). Bật clock RCC cho từng GPIO Port được dùng. Set `Port_DriverState = PORT_STATE_INIT`. |
| `[SWS_Port_00141]` `[SWS_Port_00077]` `[SWS_Port_00063]` `[SWS_Port_00138]` | `HLD` → `IPC` → `IP` | `Port_SetPinDirection()` → `Port_Ipc_SetPinDirection()` → `Port_Ip_SetPinDirection()` | - `HLD`: Kiểm tra `PORT_DEV_ERROR_DETECT`. Thứ tự:<br> 1. `PORT_E_UNINIT` nếu chua Init.<br> 2. `PORT_E_PARAM_PIN` nếu `Pin >= PORT_NUMBER_OF_PORT_PINS`.<br> 3. `PORT_E_DIRECTION_UNCHANGEABLE` nếu `DirectionChangeable == FALSE`.<br>- Bọc trong `SchM_Enter/Exit` để ghi `MODER` an toàn atomic. Không ghi đè `ODR`. |
| `[SWS_Port_00142]` `[SWS_Port_00060]` `[SWS_Port_00061]` | `HLD` → `IPC` → `IP` | `Port_RefreshPortDirection()` → `Port_Ipc_RefreshPortDirection()` | - `HLD`: Kiểm tra `PORT_E_UNINIT`.<br>- `IPC`: Duyệt qua toàn bộ danh sách chân trong `Port_ConfigType`. Bỏ qua (`continue`) các chân có `PortPinDirectionChangeable == TRUE`. Gọi `Port_Ip_SetPinDirection()` cho các chân còn lại. |
| `[SWS_Port_00143]` `[SWS_Port_00225]` | `HLD` | `Port_GetVersionInfo()` | - `HLD`: Kiểm tra `versioninfo == NULL_PTR` -> Báo lỗi `PORT_E_PARAM_POINTER`. Trích xuất các macro phiên bản và gán vào con trỏ `versioninfo`. |
| `[SWS_Port_00145]` `[SWS_Port_00125]` `[SWS_Port_00223]` | `HLD` → `IPC` → `IP` | `Port_SetPinMode()` → `Port_Ipc_SetPinMode()` → `Port_Ip_SetPinMode()` | - `HLD`: Kiểm tra DET thứ tự:<br> 1. `PORT_E_UNINIT`<br> 2. `PORT_E_PARAM_PIN`<br> 3. `PORT_E_MODE_UNCHANGEABLE` (nếu `ModeChangeable == FALSE`)<br> 4. `PORT_E_PARAM_INVALID_MODE` (nếu `Mode` không nằm trong danh sách mode hỗ trợ của Pin).<br>- `IP`: Ghi bitfield `MODER` và `AFRL/AFRH` trong Critical Section. |

---

## 5. CHECKLIST RỦI RO PHẦN CỨNG & CHUẨN BỊ BUILD

### 5.1 Hardware Quirks & Rủi ro Phần cứng (STM32F407VG)
1. **RCC AHB1 Clock Gate Latency:**
   - **Rủi ro:** Khi bật clock cho một GPIO Port trong `RCC_AHB1ENR`, thanh ghi GPIO đó cần ít nhất 2 chu kỳ AHB clock trước khi truy cập được. Nếu đọc/ghi ngay lập tức, vi điều khiển có thể bị BusFault hoặc ghi thất bại.
   - **Giải pháp:** Trong `Port_Ip_EnablePortClock()`, thực hiện thao tác đọc dummy back từ `RCC_AHB1ENR` ngay sau khi ghi bit enable để tạo trễ đồng bộ AHB bus.
2. **Glitch/Spike Prevention trên Output Pin (`[SWS_Port_00055]`):**
   - **Rủi ro:** Khi chuyển hướng chân từ Input sang Output, nếu không cấu hình mức ODR ban đầu, chân có thể phát ra xung mức HIGH ngắn ngoài ý muốn nếu ODR mặc định chứa bit 1.
   - **Giải pháp:** Bắt buộc ghi mức khởi tạo (`PortPinLevelValue`) vào `GPIOx_ODR` (hoặc thông qua `GPIOx_BSRR`) **trước** khi ghi `01` (Output) vào `GPIOx_MODER`.
3. **Atomic Write Register:**
   - `GPIOx_BSRR` cho phép ghi bit nguyên tử 1-cycle. Tuy nhiên các thanh ghi `MODER`, `PUPDR`, `OSPEEDR`, `AFRL/AFRH` yêu cầu ghi 2 bit đến 4 bit cho 1 pin (Read-Modify-Write), do đó **bắt buộc** phải dùng Critical Section `SchM_Enter_Port_...()` để tránh xung đột ngắt (Interrupt reentrancy).

### 5.2 Phụ thuộc Module MCAL khác
- **Module `Mcu`:** Phải hoàn tất khởi tạo System Clock (`Mcu_InitClock`, `Mcu_DistributePllClock`) trước khi gọi `Port_Init()` để đảm bảo AHB1 bus chạy đúng tần số cấu hình.

### 5.3 Cấu hình Include Directory cho CMake (`CMakeLists.txt`)
Cần bổ sung các đường dẫn bao hàm sau vào cấu hình biên dịch CMake target của MCAL:

```cmake
target_include_directories(${PROJECT_NAME} PRIVATE
    ${CMAKE_CURRENT_SOURCE_DIR}/STM32F407VG/MCAL/IP_MCAL/Port/inc
    ${CMAKE_CURRENT_SOURCE_DIR}/STM32F407VG/MCAL/IPC_MCAL/Port/inc
    ${CMAKE_CURRENT_SOURCE_DIR}/STM32F407VG/MCAL/HLD-MCAL/Port/inc
    ${CMAKE_CURRENT_SOURCE_DIR}/STM32F407VG/Config/Port/inc
)
```