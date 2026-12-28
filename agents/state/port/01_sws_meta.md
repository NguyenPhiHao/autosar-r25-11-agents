# Agent 01: SWS Metadata & Version Extractor (Phase 1: Spec)

## 1. Tổng quan Metadata Module Port

| Thuộc tính Metadata | Giá trị Trích xuất | Nguồn trích dẫn (SWS Document) |
| :--- | :--- | :--- |
| **Module Name** | `Port` | Page 1, Page 34 (`[ECUC_Port_00135] Module Name Port`) |
| **Module Prefix / Symbol** | `PORT` / `Port` | Page 8, Page 19 (`[SWS_Port_00051]`) |
| **Document Identification No.** | `40` | Page 1 (`Document Identification No 40: AUTOSAR_CP_SWS_PortDriver`) |
| **BSW Module ID** | `[MISSING_IN_CONTEXT: BSW Module ID number (e.g., 13) không xuất hiện trực tiếp trong đoạn văn bản SWS được cung cấp]` | N/A |
| **Document Title** | Specification of Port Driver | Page 1 |
| **Document Status** | Published | Page 1 |
| **SWS Version / Release** | **R24-11** (Date: 2024-11-27)<br>*(Lưu ý: Mọi quy tắc hệ thống tuân thủ AUTOSAR Classic R25-11 theo Chỉ thị Toàn cục)* | Page 1 (`Part of Standard Release R24-11`) |

---

## 2. Dependencies & Inter-Module Relationships (Phụ thuộc Module)

| Module phụ thuộc | Loại phụ thuộc | Mô tả chi tiết & Ràng buộc | Trích dẫn Requirement |
| :--- | :--- | :--- | :--- |
| **MCU Driver (`Mcu`)** | Hardware Init / Core | `Mcu` chịu trách nhiệm khởi tạo các thanh ghi không phải I/O nếu thanh ghi đó ảnh hưởng đến nhiều module phần cứng khác. | `[SWS_Port_00215]`, Section 3.1 `[8]` |
| **DIO Driver (`Dio`)** | Downstream Dependency | `Port` Driver phải khởi tạo toàn bộ cấu trúc Port/Pin trước khi bất kỳ hàm `Dio` nào được gọi. Nếu không, `Dio` sẽ hoạt động không xác định. | Page 8 (Section 1), Page 13 (Section 5) |
| **SPI / ADC / PWM / CAN / LIN / ICU** | Dynamic Dependency | Các driver ngoại vi dựa vào `Port` Driver để cấu hình Mode và Direction của Pin tương ứng trước khi vận hành. | Page 8, Page 13 (Section 5) |
| **Default Error Tracer (`Det`)** | Service / Diagnostic | Báo cáo các lỗi phát triển (Development Errors) thông qua API `Det_ReportError` khi `Det` được bật. | `[SWS_Port_00051]`, `[SWS_Port_00146]`, Page 30 |
| **BSW Scheduler (`SchM`)** | System Service | Cung cấp Exclusive Area (`SchM_Enter_Port_*`, `SchM_Exit_Port_*`) để đảm bảo tính nguyên tử (Atomicity) khi truy cập thanh ghi điều khiển Port. | `[SWS_Port_00075]` |

---

## 3. Thư viện & File Structure Bắt buộc (Header Inclusion Hierarchy)

### 3.1. Các Header Files Chuẩn AUTOSAR (Public & Internal)

```
[Port.h]  <-- Public Interface chính của Port Driver
  ├── [Std_Types.h]                 (Nhập các kiểu dữ liệu Std_ReturnType, Std_VersionInfoType)
  ├── [Port_Cfg.h]                  (File cấu hình Pre-Compile, Pre-processor switches & Symbolic Names)
  └── [Port_Types.h] (nếu tách rời)  (Chứa Port_ConfigType, Port_PinType, Port_PinDirectionType, Port_PinModeType)

[Port.c]  <-- Cài đặt Source Code
  ├── [Port.h]                      (Header chính)
  ├── [Port_MemMap.h]               (Quản lý phân vùng bộ nhớ MemMap)
  ├── [Det.h]                       (Nguồn gọi Det_ReportError - Optional Interface)
  └── [SchM_Port.h]                 (Quản lý Critical Section bảo vệ truy cập thanh ghi nguyên tử)
```

### 3.2. Bảng Trích xuất File Header & Kiểu Dữ liệu Nhập khẩu

| Thư viện / Header | Kiểu dữ liệu / Interface nhập khẩu | Mục đích sử dụng | Trích dẫn Requirement |
| :--- | :--- | :--- | :--- |
| **`Std_Types.h`** | `Std_ReturnType`<br>`Std_VersionInfoType` | Kiểu trả về chuẩn và cấu trúc chứa thông tin version của module AUTOSAR. | `[SWS_Port_00129]` |
| **`Det.h`** | `Det_ReportError()` | Báo cáo lỗi phát triển (Development Errors). | `[SWS_Port_00146]` |
| **`Port.h`** | `Port_ConfigType`<br>`Port_PinType`<br>`Port_PinDirectionType`<br>`Port_PinModeType` | Xuất bản kiểu dữ liệu cấu hình và tên ký hiệu (symbolic names) cho tầng ứng dụng/BSW khác. | `[SWS_Port_00208]`, `[SWS_Port_00228]` đến `[SWS_Port_00231]` |

---

## 4. Danh sách Lỗi Phát triển (Development Errors) & Mã Lỗi DET

| Tên Lỗi (Error Name) | Giá trị ID (Hex) | Tình huống kích hoạt Lỗi | Trích dẫn Requirement |
| :--- | :--- | :--- | :--- |
| `PORT_E_PARAM_PIN` | `0x0A` | Trực tiếp truyền Pin ID không hợp lệ vào API (`Port_SetPinDirection`, `Port_SetPinMode`). | `[SWS_Port_00051]`, `[SWS_Port_00077]` |
| `PORT_E_DIRECTION_UNCHANGEABLE` | `0x0B` | Gọi `Port_SetPinDirection` trên Pin không được cấu hình cho phép đổi hướng tại runtime (`PortPinDirectionChangeable = FALSE`). | `[SWS_Port_00051]`, `[SWS_Port_00077]` |
| `PORT_E_INIT_FAILED` | `0x0C` | Hàm `Port_Init` được gọi với tham số cấu hình không hợp lệ (`ConfigPtr` sai/lỗi). | `[SWS_Port_00051]`, `[SWS_Port_00077]` |
| `PORT_E_PARAM_INVALID_MODE` | `0x0D` | Trực tiếp truyền Mode không hợp lệ vào API `Port_SetPinMode`. | `[SWS_Port_00051]`, `[SWS_Port_00077]` |
| `PORT_E_MODE_UNCHANGEABLE` | `0x0E` | Gọi `Port_SetPinMode` trên Pin không được cấu hình cho phép đổi mode tại runtime (`PortPinModeChangeable = FALSE`). | `[SWS_Port_00051]`, `[SWS_Port_00223]` |
| `PORT_E_UNINIT` | `0x0F` | Gọi bất kỳ API dịch vụ nào của Port khi module chưa được khởi tạo bởi `Port_Init`. | `[SWS_Port_00051]`, `[SWS_Port_00077]` |
| `PORT_E_PARAM_POINTER` | `0x10` | Truyền con trỏ `NULL` vào API `Port_GetVersionInfo`. | `[SWS_Port_00051]`, `[SWS_Port_00225]` |