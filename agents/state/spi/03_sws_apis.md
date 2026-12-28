# BÁO CÁO TRÍCH XUẤT SWS TYPEDEFS & PUBLIC APIS (PHASE 1: SPECIFICATION)
**Module:** `Spi` (SPI Handler/Driver)  
**Standard:** AUTOSAR Classic Platform (R24-11 / R25-11 SWS Specification ID 38)  
**Trạng thái tài liệu:** Cung cấp các trang 1-26 / 116 (bị cắt ngắn từ giữa Mục 7.2.2). Các trang chi tiết thuộc Chương 8 (API Specification, từ trang 35 đến 66) chưa có trong ngữ cảnh được nạp.

---

## 1. TỔNG QUAN VỀ KIỂU DỮ LIỆU & THỰC THỂ CẤU HÌNH (DATA TYPES & CONFIGURATION ENTITIES)

Dựa trên dữ liệu từ Mục 7.2 và Mục 8.2 (Mục lục), Spi Module quy định các kiểu dữ liệu và thực thể cơ bản. Chi tiết cụ thể của từng Type Definitions như sau:

### 1.1 Dữ liệu truy cập Buffer và Độ rộng Frame (Data Access & Data Width)
Theo `[SWS_Spi_00149]`, `[SWS_Spi_00289]`, `[SWS_Spi_00290]`, và `[SWS_Spi_00437]`:
- Buffer dữ liệu được truy cập thông qua các kiểu dữ liệu chuẩn `uint8`, `uint16`, `uint32` phụ thuộc vào tham số cấu hình `SpiDataWidth` (không phụ thuộc vào kiểu con trỏ `Spi_DataBufferType`).
- **Quy tắc Ep-kiểu (Casting rules):**
  - `uint8` khi `SpiDataWidth < 9`
  - `uint16` khi `9 <= SpiDataWidth < 17`
  - `uint32` khi `17 <= SpiDataWidth`
- **Xử lý bit khi ép kiểu (`[SWS_Spi_00290]`):** Khi kiểu dữ liệu lớn hơn `SpiDataWidth` (ví dụ: `SpiDataWidth = 12`, ép kiểu `uint16`), driver chỉ truyền phần bit thấp (lower part) và bỏ qua phần bit cao; khi nhận, driver lưu phần bit thấp và điền 0 vào phần bit cao.

### 1.2 Trích xuất Type Definitions (Chương 8.2)

| Kiểu dữ liệu (Typedef) | Mô tả tóm tắt (Trích xuất từ SWS) | Trạng thái ngữ cảnh |
| :--- | :--- | :--- |
| `Spi_ConfigType` | Cấu trúc dữ liệu cấu hình Post-Build của Spi Driver. | `[MISSING_IN_CONTEXT: Chi tiết struct field tại Section 8.2.1 (Trang 35) bị thiếu do tài liệu truncated ở trang 26]` |
| `Spi_StatusType` | Trạng thái hoạt động chung của SPI Driver (`SPI_UNINIT`, `SPI_IDLE`, `SPI_BUSY`). | `[MISSING_IN_CONTEXT: Trị enum chính xác tại Section 8.2.2 (Trang 36)]` |
| `Spi_JobResultType` | Kết quả thực thi của một Job (`SPI_JOB_OK`, `SPI_JOB_PENDING`, `SPI_JOB_FAILED`, `SPI_JOB_QUEUED`). | `[MISSING_IN_CONTEXT: Trị enum chính xác tại Section 8.2.3 (Trang 37)]` |
| `Spi_SeqResultType` | Kết quả thực thi của một Sequence (`SPI_SEQ_OK`, `SPI_SEQ_PENDING`, `SPI_SEQ_FAILED`, `SPI_SEQ_CANCELLED`). | `[MISSING_IN_CONTEXT: Trị enum chính xác tại Section 8.2.4 (Trang 38)]` |
| `Spi_DataBufferType` | Kiểu phần tử dữ liệu đệm (thường là `uint8` chuẩn). | `[MISSING_IN_CONTEXT: Chi tiết typedef tại Section 8.2.5 (Trang 39)]` |
| `Spi_NumberOfDataType` | Kiểu dữ liệu chứa số lượng phần tử truyền/nhận per channel. | `[MISSING_IN_CONTEXT: Chi tiết typedef tại Section 8.2.6 (Trang 39)]` |
| `Spi_ChannelType` | Kiểu định danh Channel ID (`uint8` hoặc `uint16`). | `[MISSING_IN_CONTEXT: Chi tiết typedef tại Section 8.2.7 (Trang 40)]` |
| `Spi_JobType` | Kiểu định danh Job ID (`uint8` hoặc `uint16`). | `[MISSING_IN_CONTEXT: Chi tiết typedef tại Section 8.2.8 (Trang 40)]` |
| `Spi_SequenceType` | Kiểu định danh Sequence ID (`uint8` hoặc `uint16`). | `[MISSING_IN_CONTEXT: Chi tiết typedef tại Section 8.2.9 (Trang 41)]` |
| `Spi_HWUnitType` | Kiểu định danh Đơn vị Phần cứng SPI HW Unit ID. | `[MISSING_IN_CONTEXT: Chi tiết typedef tại Section 8.2.10 (Trang 41)]` |
| `Spi_AsyncModeType` | Chế độ truyền bất đồng bộ (`SPI_POLLING_MODE`, `SPI_INTERRUPT_MODE`). | `[MISSING_IN_CONTEXT: Chi tiết typedef tại Section 8.2.11 (Trang 42)]` |

---

## 2. DANH SÁCH PUBLIC APIS (CHAPTER 8.3)

Dưới đây là danh sách các hàm API chuẩn của Spi Module được xác định qua Mục lục (Chương 8.3). Do tài liệu bị cắt ở trang 26, Service ID, thuộc tính Sync/Async, Reentrancy, và chuỗi kiểm tra DET chi tiết của từng hàm được đánh dấu theo quy tắc bắt buộc.

| Ten API | Service ID | Sync / Async | Reentrancy | Mục đích / Hành vi ngắn gọn | Trạng thái chi tiết |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Spi_Init` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | Khởi tạo SPI Handler/Driver (`[SWS_Spi_00013]`, `[SWS_Spi_00015]`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_DeInit` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | Hủy khởi tạo SPI Handler/Driver (`[SWS_Spi_00021]`, `[SWS_Spi_00022]`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_WriteIB` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | Ghi dữ liệu vào Internal Buffer (IB) của Channel (`[SWS_Spi_00051]`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_AsyncTransmit` | `[MISSING_IN_CONTEXT]` | Asynchronous | `[MISSING_IN_CONTEXT]` | Kích hoạt truyền bất đồng bộ một Sequence (`[SWS_Spi_00018]`, `[SWS_Spi_00020]`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_ReadIB` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | Đọc dữ liệu từ Internal Buffer (IB) của Channel (`[SWS_Spi_00049]`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_SetupEB` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | `[MISSING_IN_CONTEXT]` | Thiết lập External Buffer (EB) cho Channel (`[SWS_Spi_00053]`, `[SWS_Spi_00112]`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_GetStatus` | `[MISSING_IN_CONTEXT]` | Synchronous | `[MISSING_IN_CONTEXT]` | Lấy trạng thái hoạt động hiện tại của Driver (`Spi_StatusType`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_GetJobResult` | `[MISSING_IN_CONTEXT]` | Synchronous | `[MISSING_IN_CONTEXT]` | Lấy kết quả thực thi của một Job (`Spi_JobResultType`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_GetSequenceResult` | `[MISSING_IN_CONTEXT]` | Synchronous | `[MISSING_IN_CONTEXT]` | Lấy kết quả thực thi của một Sequence (`Spi_SeqResultType`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_GetVersionInfo` | `[MISSING_IN_CONTEXT]` | Synchronous | Non-Reentrant | Lấy thông tin phiên bản module (`Std_VersionInfoType`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_SyncTransmit` | `[MISSING_IN_CONTEXT]` | Synchronous | `[MISSING_IN_CONTEXT]` | Thực hiện truyền đồng bộ một Sequence (`[SWS_Spi_00160]`, `[SWS_Spi_00025]`). | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_GetHWUnitStatus` | `[MISSING_IN_CONTEXT]` | Synchronous | `[MISSING_IN_CONTEXT]` | Lấy trạng thái của một HW SPI Peripheral unit. | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_Cancel` | `[MISSING_IN_CONTEXT]` | Asynchronous | `[MISSING_IN_CONTEXT]` | Hủy bỏ một Sequence đang truyền bất đồng bộ. | Ngữ cảnh bị thiếu từ trang 27-116. |
| `Spi_SetAsyncMode` | `[MISSING_IN_CONTEXT]` | Synchronous | `[MISSING_IN_CONTEXT]` | Cài đặt chế độ xử lý bất đồng bộ (`POLLING` hoặc `INTERRUPT`). | Ngữ cảnh bị thiếu từ trang 27-116. |

---

## 3. SCHEDULED FUNCTIONS & CALLBACK NOTIFICATIONS (CHAPTER 8.4 - 8.6)

### 3.1 Scheduled Functions (Chương 8.5)
- **`Spi_MainFunction_Handling`** (Service ID: `[MISSING_IN_CONTEXT: Chi tiết tại Section 8.5.1]`):
  - Hàm chu kỳ xử lý các tác vụ bất đồng bộ khi SPI Driver hoạt động ở chế độ Polling mode (`SPI_POLLING_MODE`).

### 3.2 Callback Notifications (Chương 8.6.3)
- **`Spi_JobEndNotification`** (`[SWS_Spi_00057]`, `[SWS_Spi_00118]`, `[SWS_Spi_00119]`):
  - Được cấu hình tĩnh cho từng Job. Được Driver gọi khi một Job hoàn tất truyền dữ liệu.
- **`Spi_SeqEndNotification`** (`[SWS_Spi_00057]`, `[SWS_Spi_00120]`):
  - Được cấu hình tĩnh cho từng Sequence. Được Driver gọi khi toàn bộ Sequence hoàn tất truyền dữ liệu.
- **Lưu ý cấp độ Level 0 (`[SWS_Spi_00109]`, Mục 7.1):** Mặc dù Notification function được định nghĩa cho Job/Sequence, chúng **KHÔNG** được gọi khi driver hoạt động ở `LEVEL 0` (Simple Synchronous).

---

## 4. QUY TRÌNH KIỂM TRA LỖI (ERROR DETECTION & HANDLING)

Dựa trên Mục 7.4 (Error Classification):

### 4.1 Development Errors (DET)
- Quy chuẩn tên mã lỗi tuân thủ `[SRS_BSW_00327]`, `[SRS_BSW_00337]`, `[SRS_BSW_00385]`.
- các mã lỗi chi tiết như `SPI_E_UNINIT`, `SPI_E_PARAM_CHANNEL`, `SPI_E_PARAM_JOB`, `SPI_E_PARAM_SEQ`, `SPI_E_PARAM_POINTER`, `SPI_E_ALREADY_INITIALIZED` nằm trong Chương 8.7 (trang 64-66).  
  `[MISSING_IN_CONTEXT: Chi tiết định nghĩa mã hex và thứ tự kiểm tra DET cụ thể của từng API tại Section 8.7 do thiếu trang 35-66]`

### 4.2 Runtime Errors
- Các lỗi trạng thái phát sinh khi vận hành bất đồng bộ (ví dụ: `SPI_E_SEQ_IN_PROCESS`, `SPI_E_SEQ_PENDING`) đã được chuyển thành Runtime Errors từ bản AUTOSAR 4.3.1 (Mục Revision History, trang 2).

### 4.3 Extended Production Errors / DEM Errors
- **`SPI_E_HARDWARE_ERROR`** (`[SWS_Spi_00384]`, Section 7.4.4.1):
  - Khi phát hiện lỗi phần cứng, SPI Driver phải dừng ngay Sequence hiện tại, báo cáo lỗi tới DEM (Diagnostic Event Manager) theo cấu hình, đồng thời chuyển trạng thái của Job sang `SPI_JOB_FAILED` và Sequence sang `SPI_SEQ_FAILED`.

---

## 5. RÀNG BUỘC HÀNH VI & CẤU HÌNH CẤP ĐỘ (LEVEL 0, 1, 2)

1. **Cấp độ chức năng (`SpiLevelDelivered`, `[SWS_Spi_00109]`, `[SWS_Spi_00110]`):**
   - **LEVEL 0:** Chỉ hỗ trợ truyền đồng bộ (`Spi_SyncTransmit`), cơ chế Polling, chính sách quản lý truy cập FIFO.
   - **LEVEL 1:** Chỉ hỗ trợ truyền bất đồng bộ (`Spi_AsyncTransmit`), sử dụng Interrupt hoặc Polling, quản lý theo độ ưu tiên (Priority).
   - **LEVEL 2:** Hỗ trợ kết hợp cả truyền đồng bộ và bất đồng bộ.
2. **Quản lý Buffer (`SpiChannelBuffersAllowed`, `[SWS_Spi_00111]`, `[SWS_Spi_00279]`):**
   - **Usage 0:** Chỉ dùng Internal Buffer (IB) (`[SWS_Spi_00052]`, cố định kích thước, bộ đệm độc lập cho TX và RX `[SWS_Spi_00438]`).
   - **Usage 1:** Chỉ dùng External Buffer (EB) (`[SWS_Spi_00053]`, ứng dụng tự quản lý bộ đệm và tính toàn vẹn dữ liệu).
   - **Usage 2:** Hỗ trợ đồng thời cả IB và EB.
3. **Chip Select (CS) Handling (`[SWS_Spi_00066]`, `[SWS_Spi_00263]`, `[SWS_Spi_00370]`):**
   - Chip Select được gắn với từng **Job** (không gắn với Channel hay Sequence).
   - CS được kích hoạt khi bắt đầu truyền Job và giải phóng khi kết thúc Job.
   - Quản lý CS có thể do phần cứng tự động thực hiện (`CS_VIA_PERIPHERAL`) hoặc do SPI Driver điều khiển trực tiếp qua GPIO/DIO (`CS_VIA_GPIO`).

---

## 6. TỔNG KẾT MỤC BỊ THIẾU TRONG NGỮ CẢNH (MISSING CONTEXT SUMMARY)

Để phục vụ cho các Phase tiếp theo (đặc biệt là Phase 2 Implement HLD/IPC/IP MCAL), hệ thống cần nạp bổ sung phần tài liệu từ **Trang 35 đến Trang 66** của file `AUTOSAR_CP_SWS_SPIHandlerDriver.pdf`. 

Các thẻ thông tin còn thiếu bao gồm:
- `[MISSING_IN_CONTEXT: Service IDs của toàn bộ 14 Public APIs và MainFunction]`
- `[MISSING_IN_CONTEXT: Chi tiết trường dữ liệu trong Spi_ConfigType và các Typedef Enum values]`
- `[MISSING_IN_CONTEXT: Thuộc tính Reentrancy và Async/Sync cụ thể của từng API]`
- `[MISSING_IN_CONTEXT: Mã Hex và bảng kiểm tra DET Error theo thứ tự (Sequence of DET checks) tại Section 8.7]`