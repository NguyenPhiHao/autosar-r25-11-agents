# Module-Specific Prompt: `Port` — HLD-MCAL Layer (AUTOSAR Classic R25-11, STM32F407VG)

> Lưu file này tại: `agents/prompts-autosar-r25-11/autosar-HLD/port-autosar-HLD/port_hld_prompt.md`
> `orchestrator.py` sẽ tự động nạp file này khi chạy `--module Port --step 3`.

## 1. Mục tiêu & Nguồn tham chiếu
Sinh **4 file tầng HLD-MCAL** cho module `Port` trên vi điều khiển **STM32F407VG**, nâng cấp từ mã nguồn nền **AUTOSAR 4.4.0** lên **AUTOSAR Classic Release R25-11 (`25.11.0`)**, tuân thủ tuyệt đối đặc tả đã trích xuất trong `agents/state/port/01_spec_r25_11.md`.

### Danh sách file xuất bắt buộc (trong `autosar-r25-11/STM32F407VG/`)
1. `MCAL/HLD-MCAL/Port/include/Port.h`
2. `MCAL/HLD-MCAL/Port/include/Port_Types.h`
3. `MCAL/HLD-MCAL/Port/include/Port_VersionInfo.h`
4. `MCAL/HLD-MCAL/Port/src/Port.c`

---

## 2. Quy chuẩn định dạng & Coding Style kế thừa từ dự án
- Giữ nguyên **Header Banner** chuẩn của dự án ở đầu mỗi file (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`, bảng `REVISION CONTROL HISTORY`).
- Chia các phân khu bằng comment khung: `INCLUDES`, `SOURCE FILE VERSION`, `FILE VERSION CHECK`, `LOCAL MACROS`, `LOCAL TYPEDEFS`, `EXTERN`, `LOCAL CONSTANTS`, `LOCAL VARIABLES`, `LOCAL FUNCTION PROTOTYPES`, `LOCAL FUNCTION`, `GLOBAL FUNCTION`.
- Mọi vùng dữ liệu/code phải bọc bằng `Port_MemMap.h`:
  - `START_CONFIG_DATA_UNSPECIFIED` / `STOP_CONFIG_DATA_UNSPECIFIED`
  - `START_VAR_CLEARED_UNSPECIFIED` / `STOP_VAR_CLEARED_UNSPECIFIED`
  - `START_CODE` / `STOP_CODE`
- Giữ nguyên macro hỗ trợ multicore:
  ```c
  #if (STD_ON == PORT_MULTICORE_SUPPORT)
      #define Port_GetCoreID() ((uint8)OsIf_GetCoreID())
  #else
      #define Port_GetCoreID() ((uint8)0UL)
  #endif
  ```
- Hỗ trợ C++ guard (`#ifdef __cplusplus extern "C" { #endif`).

---

## 3. Hợp đồng thiết kế chi tiết cho từng file

### 3.1. `Port_VersionInfo.h`
- `PORT_VENDOR_ID` = `(0x0FU)`
- `PORT_MODULE_ID` = `(0x7CU)` (`124U`) — kiểm tra lại với `01_spec_r25_11.md` nếu R25-11 quy định giá trị cụ thể.
- **BẮT BUỘC nâng cấp phiên bản AUTOSAR lên R25-11:**
  - `PORT_AR_RELEASE_MAJOR_VERSION` = `(25U)`
  - `PORT_AR_RELEASE_MINOR_VERSION` = `(11U)`
  - `PORT_AR_RELEASE_REVISION_VERSION` = `(0U)`
- Phiên bản phần mềm: `PORT_SW_MAJOR_VERSION (0x01U)`, `PORT_SW_MINOR_VERSION (0x00U)`, `PORT_SW_PATCH_VERSION (0x00U)`.

### 3.2. `Port_Types.h`
- Include `Port_Ipc_Types.h` (và `Std_Types.h` nếu chưa gián tiếp include).
- Khai báo:
  - `Port_ConfigType`: chứa `const Port_Ipc_ConfigType *PortIpcConfig_ptr;` và `const uint8 *CoreList_ptr;`
  - `Port_ModuleStateType`: `PORT_STATE_UNINITIALIZED = 0x00U`, `PORT_STATE_INITIALIZED = 0x01U`

### 3.3. `Port.h`
- Include: `Port_Ipc.h`, `Port_Cfg.h`, `Port_Types.h`, `Port_VersionInfo.h` (đảm bảo self-contained, không lỗi thiếu kiểu khi include riêng `Port.h`).
- `PORT_INSTANCE_ID` = `(0x00U)`
- **Error Codes (AUTOSAR):**
  - `PORT_E_PARAM_PIN (0x0AU)`
  - `PORT_E_DIRECTION_UNCHANGEABLE (0x0BU)`
  - `PORT_E_INIT_FAILED (0x0CU)`
  - `PORT_E_PARAM_INVALID_MODE (0x0DU)`
  - `PORT_E_MODE_UNCHANGEABLE (0x0EU)`
  - `PORT_E_UNINIT (0x0FU)`
  - `PORT_E_PARAM_POINTER (0x10U)`
- **Error Codes (Vendor):**
  - `PORT_E_WRONG_CORE (0x11U)`
  - `PORT_E_PARAM_INVALID_DIRECTION (0x12U)`
- **Service IDs:**
  - `PORT_SID_INIT (0x00U)`
  - `PORT_SID_SET_PIN_DIRECTION (0x01U)`
  - `PORT_SID_REFRESH_PORT_DIRECTION (0x02U)`
  - `PORT_SID_GET_VERSION_INFO (0x03U)`
  - `PORT_SID_SET_PIN_MODE (0x04U)`
  - `PORT_SID_RESET_PIN_MODE (0x05U)` (Vendor extension, bọc `#if (STD_ON == PORT_RESET_PIN_MODE_API)`)
- **Typedefs:**
  - `Port_PinDirectionType` (`PORT_PIN_IN = 0`, `PORT_PIN_OUT = 1`, `PORT_PIN_INOUT`)
  - `Port_PinType` (`uint8`)
  - `Port_PinModeType` (`uint32`)
- Khai báo `PORT_CONFIG_EXT` khi `#if (STD_OFF == PORT_PRECOMPILE_SUPPORT)`.
- Khai báo đầy đủ prototype 6 API:
  1. `void Port_Init(const Port_ConfigType *ConfigPtr);`
  2. `void Port_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction);` *(khi `PORT_SET_PIN_DIRECTION_API == STD_ON`)*
  3. `void Port_RefreshPortDirection(void);` *(khi `PORT_REFRESH_PORT_DIRECTION_API == STD_ON`)*
  4. `void Port_GetVersionInfo(Std_VersionInfoType *VersionInfo);` *(khi `PORT_VERSION_INFO_API == STD_ON`)*
  5. `void Port_SetPinMode(Port_PinType Pin, Port_PinModeType Mode);` *(khi `PORT_SET_PIN_MODE_API == STD_ON`)*
  6. `void Port_ResetPinMode(Port_PinType Pin);` *(Vendor extension, khi `PORT_RESET_PIN_MODE_API == STD_ON`)*

### 3.4. `Port.c`
- Include `Port.h`, `Port_VersionInfo.h`, và `#if (PORT_DEV_ERROR_DETECT == STD_ON) #include "Det.h" #endif`.
- Giữ khối `#if ... #error` kiểm tra chéo `VENDOR_ID`, `MODULE_ID`, `AR_RELEASE_*_VERSION` (`25U, 11U, 0U`), và `SW_*_VERSION` giữa `Port.c` và `Port_VersionInfo.h`.
- Biến nội bộ:
  - `extern const Port_ConfigType Port_g_c_Config;` (khi `PORT_PRECOMPILE_SUPPORT == STD_ON`)
  - `static const Port_ConfigType *s_ConfigPtr = NULL_PTR;`
- Hàm kiểm tra nội bộ (`static`):
  - `Port_ValidatePtrInit(uint8 para_CoreId_u8, const Port_ConfigType *para_Config_ptr)`
  - `Port_ValidateInitialized(uint8 ServiceID)`
  - `Port_ValidatePinId(Port_PinType PinID, uint8 ServiceID)`
- **Hợp đồng gọi xuống tầng IPC (`Port_Ipc.h`):**
  - `Port_Ipc_Init(l_ConfigPtr->PortIpcConfig_ptr);`
  - `Error_Status = Port_Ipc_SetPinDirection(Pin, Direction);` → trả về `E_OK` (0x00U) hoặc mã lỗi `PORT_E_*`
  - `(void)Port_Ipc_RefreshPortDirection();`
  - `Error_Status = Port_Ipc_SetPinMode(Pin, (uint32)Mode);` → trả về `E_OK` hoặc mã lỗi `PORT_E_*`
  - `Error_Status = Port_Ipc_ReSetPinMode(Pin);` → trả về `E_OK` hoặc mã lỗi `PORT_E_*`

---

## 4. Các lỗi từ bản cũ `4.4.0` BẮT BUỘC phải sửa khi sinh code `R25-11`
1. **Cập nhật phiên bản:** Đổi toàn bộ `0x04U / 0x04U / 0x00U` (4.4.0) sang `25U / 11U / 0U` (R25-11) ở cả `Port_VersionInfo.h` và `Port.c`.
2. **Sửa logic kiểm tra `CoreList_ptr` trong `Port_ValidatePtrInit`:**
   - BẮT BUỘC kiểm tra `NULL_PTR == Local_ConfigPtr->CoreList_ptr` trước khi truy cập mảng `CoreList_ptr[para_CoreId_u8]`.
   - Loại bỏ cấu trúc `#else` dễ gây lệch dấu ngoặc; thống nhất rõ điều kiện hợp lệ giữa `PORT_MULTICORE_SUPPORT == STD_ON` và `STD_OFF` (ví dụ `0x01U != ...` nhất quán với ý nghĩa bit/cờ enable core).
   - Bỏ `(void)Local_ConfigPtr;` thừa nếu biến đã được dùng.
3. **Sửa thứ tự & kiểu báo lỗi trong `Port_Init`:** Nếu `Port_ValidatePtrInit` trả về `E_OK`, kiểm tra tiếp `NULL_PTR != l_ConfigPtr->PortIpcConfig_ptr` trước khi gọi `Port_Ipc_Init` và cập nhật `s_ConfigPtr`.
4. **Chính xác comment docblock:** Các hàm `Port_ValidateInitialized`, `Port_ValidatePinId` phải ghi đúng `ServiceID` động và đúng tên tham số thực tế (không copy nhầm `PORT_INIT_ID (0x00)` hay `para_Pin_u8` của bản cũ).
5. **MISRA C:2012 & Warning-free:** Khởi tạo rõ `s_ConfigPtr = NULL_PTR;`, ép kiểu `(uint16)`/`(uint8)` đồng nhất khi gọi `Det_ReportError`, bọc `(void)ServiceID;` khi `PORT_DEV_ERROR_DETECT == STD_OFF`.
6. **Đối chiếu bổ sung với `01_spec_r25_11.md`:** Nếu tài liệu R25-11 có thêm API, Runtime Error, hoặc quy định mới về `SchM_Enter_Port_*` / `Port_GetVersionInfo`, bắt buộc cập nhật đầy đủ và ghi comment `@implements SWS_Port_XXXXX`.
