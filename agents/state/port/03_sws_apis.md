# Agent 03: SWS Typedefs & API Extractor — Module Port

Dưới đây là toàn bộ thông tin trích xuất từ tài liệu đặc tả chuẩn **AUTOSAR CP SWS Port Driver** (Document ID 40) theo đúng phạm vi nhiệm vụ của Phase 1.

---

## 1. Imported Types (Các kiểu dữ liệu nạp từ bên ngoài)

Căn cứ theo `[SWS_Port_00129]`:

| Module | Header File | Kiểu dữ liệu import | Mô tả |
| :--- | :--- | :--- | :--- |
| **Std** | `Std_Types.h` | `Std_ReturnType` | Trạng thái trả về chuẩn (`E_OK`, `E_NOT_OK`) |
| **Std** | `Std_Types.h` | `Std_VersionInfoType` | Cấu trúc lưu thông tin phiên bản module |

---

## 2. Type Definitions (Định nghĩa kiểu dữ liệu module Port)

### 2.1 `Port_ConfigType`
* **Mã yêu cầu:** `[SWS_Port_00228]`
* **Kiểu:** `Structure` (Hardware Dependent Structure)
* **File định nghĩa:** `Port.h`
* **Mô tả:** Kiểu cấu trúc dữ liệu bên ngoài chứa toàn bộ cấu hình khởi tạo cho module Port. Nội dung các phần tử cấu trúc phụ thuộc vào vi điều khiển (`Hardware Dependent Structure`).

### 2.2 `Port_PinType`
* **Mã yêu cầu:** `[SWS_Port_00229]`, `[SWS_Port_00013]`, `[SWS_Port_00219]`
* **Kiểu:** `Type` (Dẫn xuất từ kiểu số nguyên không dấu `uint`)
* **Kiểu cơ sở cụ thể:** `uint8`, `uint16` hoặc `uint32` tùy theo kiến trúc MCU để đạt hiệu năng tốt nhất (`[SWS_Port_00219]`). Trên STM32F407VG thường triển khai là `uint8` hoặc `uint16`.
* **Phạm vi (Range):** `0 .. <number of port pins - 1>` (Bao phủ toàn bộ các chân Port khả dụng của MCU).
* **File định nghĩa:** `Port.h`
* **Mô tả:** Kiểu dữ liệu sử dụng cho tên định danh tượng trưng (symbolic name) của từng Pin.

### 2.3 `Port_PinDirectionType`
* **Mã yêu cầu:** `[SWS_Port_00230]`, `[SWS_Port_00046]`, `[SWS_Port_00220]`
* **Kiểu:** `Enumeration`
* **File định nghĩa:** `Port.h`
* **Mô tả:** Xác định chiều/hướng vào ra của một chân port.
* **Các giá trị liệt kê:**
  | Tên Enum | Giá trị | Mô tả |
  | :--- | :---: | :--- |
  | `PORT_PIN_IN` | `0x00` | Thiết lập chân port thành chân Đầu vào (Input) |
  | `PORT_PIN_OUT` | `0x01` | Thiết lập chân port thành chân Đầu ra (Output) |

### 2.4 `Port_PinModeType`
* **Mã yêu cầu:** `[SWS_Port_00231]`, `[SWS_Port_00124]`, `[SWS_Port_00212]`, `[SWS_Port_00221]`
* **Kiểu:** `Type` (Dẫn xuất từ kiểu `uint`, có thể là `uint8`, `uint16` hoặc `uint32` theo `[SWS_Port_00221]`)
* **Phạm vi (Range):** Phụ thuộc vào phần cứng/triển khai (`Implementation specific`).
* **File định nghĩa:** `Port.h`
* **Mô tả:** Kiểu dữ liệu biểu diễn các chế độ hoạt động khác nhau của chân Port (GPIO, Alternate Functions: ADC, PWM, SPI, CAN, ICU, v.v.).

---

## 3. Development Errors (Mã lỗi phát triển - DET)

Căn cứ theo `[SWS_Port_00051]`:

| Tên định danh lỗi | Mã giá trị (Hex) | Mô tả điều kiện phát sinh |
| :--- | :---: | :--- |
| `PORT_E_PARAM_PIN` | `0x0A` | Yêu cầu Pin ID không hợp lệ / vượt dải cho phép |
| `PORT_E_DIRECTION_UNCHANGEABLE` | `0x0B` | Gọi thay đổi hướng trên chân không được cấu hình cho phép đổi hướng |
| `PORT_E_INIT_FAILED` | `0x0C` | Gọi API `Port_Init` với tham số con trỏ cấu hình sai / lỗi khởi tạo |
| `PORT_E_PARAM_INVALID_MODE` | `0x0D` | Tham số Port Pin Mode truyền vào không hợp lệ |
| `PORT_E_MODE_UNCHANGEABLE` | `0x0E` | Gọi API `Port_SetPinMode` trên chân có mode không cho phép đổi lúc runtime |
| `PORT_E_UNINIT` | `0x0F` | Gọi các API dịch vụ khác khi module Port chưa được khởi tạo |
| `PORT_E_PARAM_POINTER` | `0x10` | Gọi API với tham số truyền vào là con trỏ `NULL` (Null Pointer) |

*Ghi chú:* Module Port không có **Runtime Errors**, **Production Errors**, hoặc **Extended Production Errors** (`7.2.1`, `7.2.2`, `7.2.3`).

---

## 4. Public API Function Specifications

### 4.1 `Port_Init`
* **Mã yêu cầu:** `[SWS_Port_00140]`
* **Syntax:**
  ```c
  void Port_Init (
      const Port_ConfigType* ConfigPtr
  );
  ```
* **Service ID:** `0x00`
* **Đồng bộ / Bất đồng bộ (Sync/Async):** Synchronous
* **Khả năng tái vào (Reentrancy):** Non Reentrant
* **Parameters (in):** `ConfigPtr` — Con trỏ trỏ đến tập dữ liệu cấu hình (`Port_ConfigType`).
* **Parameters (inout):** Không có
* **Parameters (out):** Không có
* **Return Value:** `None`
* **Mô tả hành vi nghiệp vụ:**
  - `[SWS_Port_00041]`, `[SWS_Port_00042]`: Khởi tạo TẤT CẢ các cổng, các chân cổng được cấu hình theo tập cấu hình được trỏ bởi `ConfigPtr`.
  - `[SWS_Port_00078]`, `[SWS_Port_00213]`: Phải được gọi trước tiên; không có thao tác nào trên port/pin được phép hoạt động nếu `Port_Init` chưa được gọi.
  - `[SWS_Port_00002]`: Khởi tạo toàn bộ các biến nội bộ sử dụng bởi module Port về trạng thái ban đầu.
  - `[SWS_Port_00043]`: Phải triệt tiêu hiện tượng sụt áp/xung đột biến (glitches and spikes) trên các chân cổng bị tác động.
  - `[SWS_Port_00055]`: Phải thiết lập mức logic mặc định trên output latch của chân trước khi chuyển hướng chân sang Output, nhằm tránh xung nhiễu ngoài ý muốn.
  - `[SWS_Port_00121]`: Với cấu hình `VARIANT-PRE-COMPILE`, `ConfigPtr` có thể là con trỏ `NULL`.
* **Trình tự kiểm tra lỗi DET (`[SWS_Port_00077]`, `[SWS_Port_00087]`):**
  1. Kiểm tra tính hợp lệ của tham số `ConfigPtr` (nếu cấu hình Post-Build mà truyền `NULL` hoặc con trỏ không hợp lệ): báo lỗi `PORT_E_INIT_FAILED (0x0C)` và lập tức thoát hàm, không thực hiện hành vi khởi tạo.

---

### 4.2 `Port_SetPinDirection`
* **Mã yêu cầu:** `[SWS_Port_00141]`
* **Syntax:**
  ```c
  void Port_SetPinDirection (
      Port_PinType Pin,
      Port_PinDirectionType Direction
  );
  ```
* **Service ID:** `0x01`
* **Đồng bộ / Bất đồng bộ (Sync/Async):** Synchronous
* **Khả năng tái vào (Reentrancy):** Reentrant (Reentrant nếu truy cập trên các chân khác nhau, kể cả cùng thuộc một port vật lý `[SWS_Port_00054]`).
* **Parameters (in):**
  - `Pin`: Số định danh chân cổng (Port Pin ID number).
  - `Direction`: Hướng cần thiết lập (`PORT_PIN_IN` hoặc `PORT_PIN_OUT`).
* **Parameters (inout):** Không có
* **Parameters (out):** Không có
* **Return Value:** `None`
* **Tiền điều kiện compile:** `[SWS_Port_00086]` API này chỉ khả dụng khi tham số cấu hình Pre-compile `PortSetPinDirectionApi == STD_ON` (`TRUE`).
* **Mô tả hành vi nghiệp vụ:**
  - `[SWS_Port_00063]`, `[SWS_Port_00137]`: Đặt hướng của chân được chỉ định tại thời điểm runtime nếu chân đó được cấu hình cho phép đổi hướng.
  - `[SWS_Port_00138]`: Việc chuyển đổi hướng không được làm thay đổi mức logic đã lưu trong thanh ghi chốt đầu ra (output latch).
* **Trình tự kiểm tra lỗi DET (`[SWS_Port_00077]`, `[SWS_Port_00087]`):**
  1. Kiểm tra trạng thái khởi tạo module: Nếu module chưa khởi tạo -> Báo lỗi `PORT_E_UNINIT (0x0F)` -> Thoát.
  2. Kiểm tra tham số `Pin`: Nếu `Pin` không hợp lệ (vượt dải cấu hình) -> Báo lỗi `PORT_E_PARAM_PIN (0x0A)` -> Thoát.
  3. Kiểm tra thuộc tính cho phép thay đổi hướng của pin: Nếu pin cấu hình cố định hướng (`PortPinDirectionChangeable == FALSE`) -> Báo lỗi `PORT_E_DIRECTION_UNCHANGEABLE (0x0B)` -> Thoát.

---

### 4.3 `Port_RefreshPortDirection`
* **Mã yêu cầu:** `[SWS_Port_00142]`
* **Syntax:**
  ```c
  void Port_RefreshPortDirection (
      void
  );
  ```
* **Service ID:** `0x02`
* **Đồng bộ / Bất đồng bộ (Sync/Async):** Synchronous
* **Khả năng tái vào (Reentrancy):** Non Reentrant
* **Parameters (in):** Không có
* **Parameters (inout):** Không có
* **Parameters (out):** Không có
* **Return Value:** `None`
* **Mô tả hành vi nghiệp vụ:**
  - `[SWS_Port_00060]`: Làm mới (refresh) lại hướng phần cứng của tất cả các chân cổng về đúng hướng cấu hình ban đầu (`PortPinDirection`).
  - `[SWS_Port_00061]`, `[SWS_Port_00066]`: Phải **LOẠI TRỪ** (không refresh) những chân được cấu hình là cho phép đổi hướng động lúc runtime (`PortPinDirectionChangeable == TRUE`).
* **Trình tự kiểm tra lỗi DET (`[SWS_Port_00077]`, `[SWS_Port_00087]`):**
  1. Kiểm tra trạng thái khởi tạo module: Nếu module chưa khởi tạo -> Báo lỗi `PORT_E_UNINIT (0x0F)` -> Thoát.

---

### 4.4 `Port_GetVersionInfo`
* **Mã yêu cầu:** `[SWS_Port_00143]`
* **Syntax:**
  ```c
  void Port_GetVersionInfo (
      Std_VersionInfoType* versioninfo
  );
  ```
* **Service ID:** `0x03`
* **Đồng bộ / Bất đồng bộ (Sync/Async):** Synchronous
* **Khả năng tái vào (Reentrancy):** Reentrant
* **Parameters (in):** Không có
* **Parameters (inout):** Không có
* **Parameters (out):** `versioninfo` — Con trỏ vùng nhớ lưu thông tin phiên bản của module (vendor ID, module ID, SW major/minor/patch versions).
* **Return Value:** `None`
* **Trình tự kiểm tra lỗi DET (`[SWS_Port_00225]`, `[SWS_Port_00077]`, `[SWS_Port_00087]`):**
  1. Kiểm tra con trỏ `versioninfo`: Nếu `versioninfo == NULL_PTR` -> Báo lỗi `PORT_E_PARAM_POINTER (0x10)` -> Thoát.

---

### 4.5 `Port_SetPinMode`
* **Mã yêu cầu:** `[SWS_Port_00145]`
* **Syntax:**
  ```c
  void Port_SetPinMode (
      Port_PinType Pin,
      Port_PinModeType Mode
  );
  ```
* **Service ID:** `0x04`
* **Đồng bộ / Bất đồng bộ (Sync/Async):** Synchronous
* **Khả năng tái vào (Reentrancy):** Reentrant (Reentrant nếu truy cập trên các chân khác nhau `[SWS_Port_00128]`).
* **Parameters (in):**
  - `Pin`: Số định danh chân cổng (Port Pin ID number).
  - `Mode`: Chế độ hoạt động mới cần gán cho chân cổng.
* **Parameters (inout):** Không có
* **Parameters (out):** Không có
* **Return Value:** `None`
* **Tiền điều kiện compile:** Chỉ khả dụng khi tham số cấu hình Pre-compile `PortSetPinModeApi == STD_ON` (`TRUE`).
* **Mô tả hành vi nghiệp vụ:**
  - `[SWS_Port_00125]`: Thiết lập chế độ hoạt động của chân cổng được chỉ định lúc runtime.
* **Trình tự kiểm tra lỗi DET (`[SWS_Port_00077]`, `[SWS_Port_00087]`, `[SWS_Port_00223]`):**
  1. Kiểm tra trạng thái khởi tạo module: Nếu module chưa khởi tạo -> Báo lỗi `PORT_E_UNINIT (0x0F)` -> Thoát.
  2. Kiểm tra tham số `Pin`: Nếu `Pin` không hợp lệ -> Báo lỗi `PORT_E_PARAM_PIN (0x0A)` -> Thoát.
  3. Kiểm tra tính thay đổi được của Mode: Nếu chân được cấu hình không cho phép đổi mode (`PortPinModeChangeable == FALSE`) -> Báo lỗi `PORT_E_MODE_UNCHANGEABLE (0x0E)` -> Thoát (`[SWS_Port_00223]`).
  4. Kiểm tra tham số `Mode`: Nếu `Mode` không nằm trong danh sách các mode hợp lệ được cấu hình cho chân đó -> Báo lỗi `PORT_E_PARAM_INVALID_MODE (0x0D)` -> Thoát.

---

## 5. Bảng tổng hợp API Service IDs & Đặc tính thực thi

| Hàm API | Service ID | Sync / Async | Reentrancy | Điều kiện Pre-compile Switch |
| :--- | :---: | :---: | :---: | :---: |
| `Port_Init` | `0x00` | Synchronous | Non Reentrant | Không (Bắt buộc) |
| `Port_SetPinDirection` | `0x01` | Synchronous | Reentrant | `PORT_SET_PIN_DIRECTION_API == STD_ON` |
| `Port_RefreshPortDirection` | `0x02` | Synchronous | Non Reentrant | Không (Bắt buộc) |
| `Port_GetVersionInfo` | `0x03` | Synchronous | Reentrant | `PORT_VERSION_INFO_API == STD_ON` |
| `Port_SetPinMode` | `0x04` | Synchronous | Reentrant | `PORT_SET_PIN_MODE_API == STD_ON` |

---

## 6. Scheduled Functions & Callbacks

* **Scheduled Functions (Hàm định kỳ):** Căn cứ theo mục `8.5`, module Port **không có** bất kỳ hàm lập lịch chu kỳ nào (`No scheduled functions`).
* **Callback Notifications:** Căn cứ theo mục `8.4`, module Port **không phát sinh** bất kỳ callback notification nào lên các tầng trên. Các ngắt ngoại vi/chân cắm được chuyển qua ICU driver hoặc driver chuyên biệt khác.

---

## 7. Interfaces yêu cầu từ các module khác (Expected Interfaces)

Căn cứ theo mục `8.6`:
* **Mandatory Interfaces:** Không có (`None`).
* **Optional Interfaces (`[SWS_Port_00146]`):**
  - Hàm: `Det_ReportError`
  - Header File: `Det.h`
  - Cú pháp: `Std_ReturnType Det_ReportError (uint16 ModuleId, uint8 InstanceId, uint8 ApiId, uint8 ErrorId)`
  - Mô tả: Dịch vụ thông báo lỗi phát triển (Development Error Tracer).
* **Configurable Interfaces:** Không có (`None`).