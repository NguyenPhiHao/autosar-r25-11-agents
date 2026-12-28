# Agent 02: Báo cáo Trích xuất Phân loại Lỗi SWS (SWS Error Classification Extractor) - Module SPI

---

## 1. TỔNG QUAN VÀ PHẠM VI TRÍCH XUẤT

- **Module:** Spi (SPI Handler/Driver)
- **Tài liệu tham chiếu:** AUTOSAR CP SWS SPI Handler/Driver (R24-11 / R25-11 Baseline)
- **Tình trạng ngữ cảnh (Context Status):** Ngữ cảnh đầu vào bị cắt ở **Trang 26/116** (`[TRUNCATED AT PAGE 26: reached max_chars=45000]`).
- **Quy tắc tuân thủ:** Chi tiết bảng mã lỗi Hex, Service ID và điều kiện kiểm tra DET/Runtime chi tiết nằm ở Mục 7.4 (Trang 32-34) và Mục 8.7 (Trang 64-66) đã bị thiếu trong văn bản được cung cấp. Tất cả thông tin dưới đây được trích xuất trực tiếp từ các trang 1–26 sẵn có và ghi chú thẻ `[MISSING_IN_CONTEXT: ...]` đối với các phần bị cắt.

---

## 2. BẢNG PHÂN LOẠI LỖI TRÍCH XUẤT TỪ NGỮ CẢNH (PAGES 1 - 26)

### 2.1. Extended Production Errors / DEM Errors

| Tên Lỗi (Error Name) | Phân loại | Mã Hex / ID | Điều kiện Kích hoạt (Trigger Condition) | Yêu cầu SWS Liên quan |
| :--- | :--- | :--- | :--- | :--- |
| `SPI_E_HARDWARE_ERROR` | Extended Production Error (DEM) | `[MISSING_IN_CONTEXT: Mã ID DEM cụ thể từ Section 7.4.4.1]` | Kích hoạt khi phát hiện lỗi phần cứng trong quá trình truyền dữ liệu (sync hoặc async). SPI Driver lập tức dừng Sequence hiện tại, báo lỗi sang DEM, chuyển trạng thái Job sang `SPI_JOB_FAILED` và Sequence sang `SPI_SEQ_FAILED`. | `[SWS_Spi_00384]` |

---

### 2.2. Runtime Errors

| Tên Lỗi (Error Name) | Phân loại | Mã Hex / ID | Điều kiện Kích hoạt (Trigger Condition) | Yêu cầu SWS Liên quan |
| :--- | :--- | :--- | :--- | :--- |
| `SPI_E_SEQ_IN_PROCESS` | Runtime Error | `[MISSING_IN_CONTEXT: Mã Hex từ Section 7.4.2]` | Yêu cầu truyền Sequence khi Sequence đó đang trong quá trình xử lý/truyền dữ liệu. *(Đã chuyển từ DET sang Runtime error từ phiên bản 4.3.1)*. | Lịch sử thay đổi (Page 2) |
| `SPI_E_SEQ_PENDING` | Runtime Error | `[MISSING_IN_CONTEXT: Mã Hex từ Section 7.4.2]` | Yêu cầu truyền Sequence đang ở trạng thái chờ (Pending). *(Đã chuyển từ DET sang Runtime error từ phiên bản 4.3.1)*. | Lịch sử thay đổi (Page 2) |

---

### 2.3. Development Errors (DET)

| Tên Lỗi (Error Name) | Phân loại | Mã Hex / ID | Điều kiện Kích hoạt (Trigger Condition) | Yêu cầu SWS Liên quan |
| :--- | :--- | :--- | :--- | :--- |
| `SPI_E_PARAM_POINTER` | Development Error | `[MISSING_IN_CONTEXT: Mã Hex từ Section 7.4.1 / 8.7.1]` | Truyền con trỏ NULL vào các hàm API yêu cầu tham chiếu con trỏ hợp lệ. | Lịch sử thay đổi (Page 4), `[SWS_Spi_00371]` |
| `[MISSING_IN_CONTEXT]` | Development Error | `[MISSING_IN_CONTEXT: Danh sách chi tiết các mã lỗi DET như SPI_E_UNINIT, SPI_E_PARAM_CHANNEL, SPI_E_PARAM_JOB, SPI_E_PARAM_SEQ, SPI_E_PARAM_LENGTH]` | Các lỗi kiểm tra tham số API và trạng thái khởi tạo của module Spi. | Section 7.4.1 & Section 8.7.1 |

---

## 3. TRUY VẾT YÊU CẦU QUẢN LÝ LỖI (REQUIREMENTS TRACING)

Dựa trên bảng trích xuất yêu cầu (Trang 16 - 18):

| SWS ID | Quy chuẩn BSW / SPAL | Mô tả Quy định Lỗi |
| :--- | :--- | :--- |
| `[SWS_Spi_00004]` | `[SRS_BSW_00327]`, `[SRS_BSW_00337]`, `[SRS_BSW_00385]` | Quy định quy chuẩn đặt tên mã lỗi và phân loại lỗi phát triển (Development Error Classification) cho BSW Spi Driver. |
| `[SWS_Spi_00015]` | `[SRS_BSW_00406]` | Xử lý lỗi khi gọi API khi Driver chưa được khởi tạo (Uninitialized State). |
| `[SWS_Spi_00021]` | `[SRS_SPAL_12064]` | Báo lỗi khi thay đổi chế độ hoạt động (Operation Mode) gây ảnh hưởng/sụt giảm đến các tiến trình đang chạy. |
| `[SWS_Spi_00025]` | `[SRS_SPAL_12064]` | Từ chối hoặc báo lỗi khi yêu cầu thao tác vi phạm trạng thái truyền dữ liệu đồng bộ. |
| `[SWS_Spi_00384]` | Production Hardware Error | Khi lỗi phần cứng xảy ra: Dừng Sequence, ghi nhận báo cáo DEM, cập nhật `SPI_JOB_FAILED` và `SPI_SEQ_FAILED`. |

---

## 4. CHI TIẾT THÔNG TIN THIẾU TRONG NGỮ CẢNH (MISSING CONTEXT REPORT)

[MISSING_IN_CONTEXT: Chi tiết Section 7.4 (Error Classification, trang 32-34) và Section 8.7 (Error Detection, trang 64-66) bao gồm bảng mã Hex định danh (Error ID), Service ID của từng API, và danh sách đầy đủ các Development Errors / Runtime Errors / Extended Production Errors đã bị cắt do vượt quá giới hạn độ dài dữ liệu nạp (Truncated at Page 26).]