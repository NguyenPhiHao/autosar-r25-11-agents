# BÁO CÁO PHÂN LOẠI LỖI SWS (PHASE 1: SPECIFICATION) - MODULE PORT

---

## 1. TỔNG QUAN PHÂN LOẠI LỖI (ERROR CLASSIFICATION OVERVIEW)

Dựa trên tài liệu AUTOSAR CP SWS Port Driver, phân loại lỗi cho module Port như sau:

| Loại Lỗi (Error Category) | Trạng Thái Có Tồn Tại (Status) | Mô Tả |
| :--- | :--- | :--- |
| **Development Errors (DET)** | **CÓ** | Phát hiện các vi phạm tham số API, vi phạm trạng thái khởi tạo hoặc cấu hình không hợp lệ trong giai đoạn phát triển (`[SWS_Port_00051]`). |
| **Runtime Errors** | **KHÔNG** | SWS quy định: *"There are no runtime errors."* (Mục 7.2.1) |
| **Production Errors** | **KHÔNG** | SWS quy định: *"There are no production errors."* (Mục 7.2.2) |
| **Extended Production Errors** | **KHÔNG** | SWS quy định: *"There are no extended production errors."* (Mục 7.2.3) |
| **Transient Faults** | **KHÔNG** | Không có quy định về Transient Faults trong SWS Port Driver. |

---

## 2. BẢNG CHI TIẾT LỖI PHÁT TRIỂN (DEVELOPMENT ERRORS - DET)

Tất cả các Development Errors được định nghĩa trong `[SWS_Port_00051]` và chi tiết hóa trong các mục 7.3, 8.3:

| Error Name | Error Code (Hex) | SWS Requirement ID | Trigger Condition (Điều kiện kích hoạt) | APIs Affected | Required Action Upon Detection (`[SWS_Port_00087]`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PORT_E_PARAM_PIN` | `0x0A` | `[SWS_Port_00051]`, `[SWS_Port_00077]` | Truyền tham số ID Pin không hợp lệ / nằm ngoài dải port pin đã được cấu hình. | `Port_SetPinDirection`<br>`Port_SetPinMode` | Bỏ qua chức năng, báo lỗi sang DET (nếu bật), trả về ngay không thực hiện hành động. |
| `PORT_E_DIRECTION_UNCHANGEABLE` | `0x0B` | `[SWS_Port_00051]`, `[SWS_Port_00077]` | Gọi thay đổi hướng pin (`Port_SetPinDirection`) đối với Pin không được cấu hình cho phép đổi hướng tại runtime (`PortPinDirectionChangeable == FALSE`). | `Port_SetPinDirection` | Bỏ qua chức năng, báo lỗi sang DET (nếu bật), trả về ngay không thực hiện hành động. |
| `PORT_E_INIT_FAILED` | `0x0C` | `[SWS_Port_00051]`, `[SWS_Port_00087]` | Hàm `Port_Init` được gọi với tham số cấu hình không hợp lệ (ví dụ: con trỏ NULL trong biến thể không phải Pre-Compile hoặc dữ liệu cấu hình hỏng). | `Port_Init` | Bỏ qua khởi tạo, báo lỗi sang DET (nếu bật), trả về ngay không thực hiện hành động. |
| `PORT_E_PARAM_INVALID_MODE` | `0x0D` | `[SWS_Port_00051]`, `[SWS_Port_00077]` | Mode truyền vào hàm `Port_SetPinMode` không hợp lệ / không được hỗ trợ bởi vi điều khiển hoặc cấu hình. | `Port_SetPinMode` | Bỏ qua chức năng, báo lỗi sang DET (nếu bật), trả về ngay không thực hiện hành động. |
| `PORT_E_MODE_UNCHANGEABLE` | `0x0E` | `[SWS_Port_00051]`, `[SWS_Port_00223]` | Gọi `Port_SetPinMode` khi thuộc tính `PortPinModeChangeable` của Pin đó được cấu hình là `FALSE`. | `Port_SetPinMode` | Bỏ qua chức năng, báo lỗi sang DET (nếu bật), trả về ngay không thực hiện hành động. |
| `PORT_E_UNINIT` | `0x0F` | `[SWS_Port_00051]`, `[SWS_Port_00213]` | Gọi bất kỳ dịch vụ API nào của Port (trừ `Port_GetVersionInfo`) trước khi module được khởi tạo thành công bằng `Port_Init`. | `Port_SetPinDirection`<br>`Port_SetPinMode`<br>`Port_RefreshPortDirection` | Bỏ qua chức năng, báo lỗi sang DET (nếu bật), trả về ngay không thực hiện hành động. |
| `PORT_E_PARAM_POINTER` | `0x10` | `[SWS_Port_00051]`, `[SWS_Port_00225]` | Truyền con trỏ `NULL` làm tham số đầu ra cho hàm `Port_GetVersionInfo` (khi DET được bật). | `Port_GetVersionInfo` | Bỏ qua chức năng, báo lỗi sang DET (nếu bật), trả về ngay không thực hiện hành động. |

---

## 3. THỨ TỰ KIỂM TRA THAM SỐ API (API PARAMETER CHECKING ORDER RULES)

Theo yêu cầu `[SWS_Port_00077]` và `[SWS_Port_00087]`:
1. **Thứ tự kiểm tra:** Nếu chế độ phát hiện lỗi phát triển (Development Error Detection) được bật, module Port **PHẢI** kiểm tra các tham số hàm theo đúng thứ tự được truyền vào.
2. **Nguyên tắc ngắt sớm (Early Exit):** Ngay khi một kiểm tra lỗi thất bại, module phải báo lỗi tương ứng tới DET, dừng ngay lập tức mọi kiểm tra tham số tiếp theo và thoát khỏi hàm mà không thực thi bất kỳ thao tác phần cứng nào (`[SWS_Port_00087]`).

### 3.1. Chi tiết thứ tự kiểm tra theo từng API:

#### 1. `Port_Init(const Port_ConfigType* ConfigPtr)`
- **Bước 1:** Kiểm tra tính hợp lệ của `ConfigPtr` (nếu cấu hình yêu cầu Post-Build/Link-Time nhưng `ConfigPtr == NULL`).
  - *Lỗi:* `PORT_E_INIT_FAILED` (`0x0C`).

#### 2. `Port_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction)`
- **Bước 1:** Kiểm tra trạng thái khởi tạo module.
  - *Lỗi:* `PORT_E_UNINIT` (`0x0F`).
- **Bước 2:** Kiểm tra tham số đầu tiên `Pin` (Pin ID hợp lệ).
  - *Lỗi:* `PORT_E_PARAM_PIN` (`0x0A`).
- **Bước 3:** Kiểm tra xem Pin có được cấu hình cho phép đổi hướng hay không (`PortPinDirectionChangeable`).
  - *Lỗi:* `PORT_E_DIRECTION_UNCHANGEABLE` (`0x0B`).

#### 3. `Port_SetPinMode(Port_PinType Pin, Port_PinModeType Mode)`
- **Bước 1:** Kiểm tra trạng thái khởi tạo module.
  - *Lỗi:* `PORT_E_UNINIT` (`0x0F`).
- **Bước 2:** Kiểm tra tham số đầu tiên `Pin` (Pin ID hợp lệ).
  - *Lỗi:* `PORT_E_PARAM_PIN` (`0x0A`).
- **Bước 3:** Kiểm tra tham số thứ hai `Mode` (Mode có nằm trong dải hợp lệ của phần cứng/cấu hình).
  - *Lỗi:* `PORT_E_PARAM_INVALID_MODE` (`0x0D`).
- **Bước 4:** Kiểm tra xem Pin có được cấu hình cho phép đổi mode hay không (`PortPinModeChangeable == TRUE`) (`[SWS_Port_00223]`).
  - *Lỗi:* `PORT_E_MODE_UNCHANGEABLE` (`0x0E`).

#### 4. `Port_RefreshPortDirection(void)`
- **Bước 1:** Kiểm tra trạng thái khởi tạo module.
  - *Lỗi:* `PORT_E_UNINIT` (`0x0F`).

#### 5. `Port_GetVersionInfo(Std_VersionInfoType* versioninfo)`
- **Bước 1:** Kiểm tra con trỏ đầu ra `versioninfo` khác `NULL` (`[SWS_Port_00225]`).
  - *Lỗi:* `PORT_E_PARAM_POINTER` (`0x10`).

---

## 4. PHÂN TÍCH LỖI NGOÀI DEVELOPMENT (NON-DEVELOPMENT ERRORS ANALYSIS)

- **Runtime Errors:** Không có quy định trong SWS Port Driver.
- **Production Errors (DEM):** Đã bị loại bỏ khỏi SWS Port Driver từ các phiên bản CP trước đó (Release 4.3.0) nhằm tối ưu hóa MCAL layer. Port Driver chỉ tập trung vào việc định cấu hình phần cứng tĩnh và động ở cấp thấp, không phát sinh sự kiện chẩn đoán chẩn đoán OBD/DEM trực tiếp.
- **Extended Production / Transient Errors:** Không áp dụng đối với Port Driver Module.

---

## 5. KIỂM TRA MỨC ĐỘ ĐẦY ĐỦ CỦA NGỮ CẢNH (MISSING CONTEXT CHECK)

- Ngữ cảnh cung cấp từ SWS Port Driver (CP R24-11) đã chứa **đầy đủ 100%** thông tin về mã lỗi DET, Service IDs liên quan, và quy tắc xử lý lỗi của lớp HLD.
- Không phát hiện thiếu thông tin ngữ cảnh SWS đối với phân loại lỗi Port Driver.