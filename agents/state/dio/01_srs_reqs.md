# BÁO CÁO PHÂN TÍCH VÀ TRÍCH XUẤT YÊU CẦU PHẦN MỀM (SWE.1 - SRS PARSER)
**Phân Hệ:** AUTOSAR MCAL DIO Driver (`Dio`)  
**Tiêu Chuẩn Tham Chiếu:** AUTOSAR CP R24-11 SWS DIO Driver (Document ID: 20)  
**Mục Tiêu:** Trích xuất toàn bộ yêu cầu chức năng, phi chức năng, kiểu dữ liệu, danh mục lỗi, và API từ tài liệu SRS/SWS nạp vào.

---

## 1. TỔNG QUAN VỀ MODULE DIO DRIVER

Module DIO Driver cung cấp các dịch vụ đọc/ghi đồng bộ trực tiếp tới các chân (Channels), cổng (Ports), và nhóm chân (Channel Groups) của vi điều khiển. Driver hoạt động trên các tài nguyên phần cứng đã được cấu hình hướng và chức năng bởi **Port Driver**.

### Phụ thuộc giữa các Module (Dependencies)
- **Port Driver Module:**
  - `[SWS_Dio_00061]` Module Dio KHÔNG cung cấp API khởi tạo hoặc cấu hình tổng thể cho cấu trúc Port. Việc này do Port Driver đảm nhiệm.
  - `[SWS_Dio_00063]` Module Dio phải thích ứng cấu hình và cách sử dụng với vi điều khiển và ECU cụ thể.
  - `[SWS_Dio_00102]` Người dùng Dio chỉ được gọi các hàm Dio sau khi Port Driver đã khởi tạo. Nếu không, hành vi là không xác định (undefined behavior).
- **Default Error Tracer (DET):**
  - `[SWS_Dio_00194]` File `Dio.c` phải include `Det.h` nếu tính năng phát hiện lỗi phát triển (DET) được bật.

---

## 2. MA TRẬN TRUY VẾT YÊU CẦU (REQUIREMENTS TRACING MATRIX)

| Mã Yêu Cầu Upstream (SRS) | Mô Tả Yêu Cầu SRS | Mã Yêu Cầu SWS AUTOSAR Tương Ứng |
| :--- | :--- | :--- |
| `[SRS_BSW_00323]` | Kiểm tra tính hợp lệ của tham số API truyền vào | `[SWS_Dio_00074]`, `[SWS_Dio_00075]`, `[SWS_Dio_00114]`, `[SWS_Dio_00189]` |
| `[SRS_BSW_00344]` | Hỗ trợ cấu hình tại Link-Time | `[SWS_Dio_00001]`, `[SWS_Dio_00002]` |
| `[SRS_BSW_00350]` | Bật/Tắt phát hiện và báo cáo lỗi phát triển (DET) | `[SWS_Dio_00194]` |
| `[SRS_BSW_00396]` | Xác định lớp cấu hình (Configuration Classes) và Multiplicity | `[SWS_Dio_00129]` |
| `[SRS_BSW_00411]` | Áp dụng quy tắc đặt tên cho công tắc bật/tắt sự tồn tại của API | `[SWS_Dio_00139]` |
| `[SRS_Dio_12003]` | Dịch vụ ghi từ dữ liệu (data word) vào DIO Port | `[SWS_Dio_00004]`, `[SWS_Dio_00007]`, `[SWS_Dio_00034]`, `[SWS_Dio_00035]`, `[SWS_Dio_00051]`, `[SWS_Dio_00053]`, `[SWS_Dio_00089]`, `[SWS_Dio_00105]`, `[SWS_Dio_00108]`, `[SWS_Dio_00200]`, `[SWS_Dio_00201]`, `[SWS_Dio_00202]`, `[SWS_Dio_00203]`, `[SWS_Dio_00204]` |
| `[SRS_Dio_12004]` | Dịch vụ ghi số lượng bit kề nhau vào một phần của DIO Port | `[SWS_Dio_00008]`, `[SWS_Dio_00021]`, `[SWS_Dio_00039]`, `[SWS_Dio_00040]`, `[SWS_Dio_00051]`, `[SWS_Dio_00056]`, `[SWS_Dio_00089]`, `[SWS_Dio_00090]`, `[SWS_Dio_00091]` |
| `[SRS_Dio_12005]` | Dịch vụ ghi truy cập từng DIO Channel riêng lẻ | `[SWS_Dio_00006]`, `[SWS_Dio_00028]`, `[SWS_Dio_00029]`, `[SWS_Dio_00051]`, `[SWS_Dio_00079]`, `[SWS_Dio_00089]`, `[SWS_Dio_00127]`, `[SWS_Dio_00128]` |
| `[SRS_Dio_12006]` | Dịch vụ đọc từ dữ liệu (data word) từ DIO Port | `[SWS_Dio_00013]`, `[SWS_Dio_00031]`, `[SWS_Dio_00051]`, `[SWS_Dio_00053]`, `[SWS_Dio_00089]`, `[SWS_Dio_00104]` |
| `[SRS_Dio_12007]` | Dịch vụ đọc số lượng bit kề nhau từ một phần của DIO Port | `[SWS_Dio_00014]`, `[SWS_Dio_00021]`, `[SWS_Dio_00037]`, `[SWS_Dio_00051]`, `[SWS_Dio_00056]`, `[SWS_Dio_00089]`, `[SWS_Dio_00092]`, `[SWS_Dio_00093]` |
| `[SRS_Dio_12008]` | Dịch vụ đọc 1 bit của 1 DIO Channel | `[SWS_Dio_00011]`, `[SWS_Dio_00027]`, `[SWS_Dio_00051]`, `[SWS_Dio_00089]`, `[SWS_Dio_00127]`, `[SWS_Dio_00128]` |
| `[SRS_Dio_12352]` | Đọc/ghi DIO Ports, Channel Groups và Channels | `[SWS_Dio_00012]`, `[SWS_Dio_00064]`, `[SWS_Dio_00070]`, `[SWS_Dio_00083]`, `[SWS_Dio_00084]`, `[SWS_Dio_00109]` |
| `[SRS_Dio_12355]` | Cấu hình tên gợi nhớ (Symbolic Names) | `[SWS_Dio_00017]`, `[SWS_Dio_00020]`, `[SWS_Dio_00022]`, `[SWS_Dio_00026]` |
| `[SRS_Dio_12424]` | Đảm bảo tính nguyên tố (Atomicity) khi truy cập DIO | `[SWS_Dio_00005]`, `[SWS_Dio_00060]` |
| `[SRS_Dio_12900]` | Cung cấp dịch vụ đảo mức (Flip) chân DIO | `[SWS_Dio_00191]`, `[SWS_Dio_00192]`, `[SWS_Dio_00193]` |
| `[SRS_SPAL_12064]`| Báo lỗi nếu thay đổi chế độ hoạt động làm suy giảm vận hành | `[SWS_Dio_00001]`, `[SWS_Dio_00002]` |
| `[SRS_SPAL_12263]`| Cho phép cấu hình kiểu tham số tại Link-Time | `[SWS_Dio_00017]`, `[SWS_Dio_00020]`, `[SWS_Dio_00022]` |
| `[SRS_SPAL_12448]`| Quy định hành vi sau khi phát hiện lỗi phát triển | `[SWS_Dio_00074]`, `[SWS_Dio_00075]`, `[SWS_Dio_00114]`, `[SWS_Dio_00119]` |
| `[SRS_SPAL_12461]`| Quy tắc khởi tạo thanh ghi điều khiển | `[SWS_Dio_00001]`, `[SWS_Dio_00002]` |
| `[SRS_SPAL_12462]`| Công bố thiết lập khởi tạo thanh ghi | `[SWS_Dio_00001]`, `[SWS_Dio_00002]` |
| `[SRS_SPAL_12463]`| Tổng hợp và chuyển tiếp thiết lập khởi tạo thanh ghi | `[SWS_Dio_00001]`, `[SWS_Dio_00002]` |

---

## 3. YÊU CẦU CHỨC NĂNG & PHI CHỨC NĂNG CHITIẾT (SWS REQUIREMENTS)

### 3.1. Hành Vi Chung (General Behaviour)
- `[SWS_Dio_00051]` Các dịch vụ Read/Write của Dio là **đồng bộ (synchronous)** và **không được buffer dữ liệu**.
- `[SWS_Dio_00005]` Tất cả dịch vụ Read/Write phải đảm bảo **tính nhất quán dữ liệu (Data Consistency)**. Không cho phép chuỗi Read-Modify-Write bị ngắt giữa chừng (Interruptible RMW is forbidden).
- `[SWS_Dio_00089]` Giá trị logic phần mềm của Channel chỉ bao gồm `STD_HIGH` hoặc `STD_LOW`.
- `[SWS_Dio_00128]` 1 chân GPIO tổng quát đại diện cho 1 DIO Channel.
- `[SWS_Dio_00127]` Hướng Input/Output của chân DIO do Port Driver cấu hình.
- `[SWS_Dio_00053]` Một DIO Port là nhóm các DIO Channels được điều khiển bởi phần cứng (thường qua 1 thanh ghi phần cứng).
- `[SWS_Dio_00056]` Một DIO Channel Group là sự kết hợp hợp lệ về mặt logic của nhiều DIO Channels **kề nhau (adjoining)** trong cùng một DIO Port.
- `[SWS_Dio_00060]` Tất cả các hàm Read/Write của Dio phải có tính **Khả tái nhập (Re-entrant)** để hỗ trợ truy cập đồng thời từ nhiều Layer/Driver cấp cao hơn.
- `[SWS_Dio_00026]` Cấu hình module Dio phải cung cấp tên gợi nhớ (Symbolic Names) cho từng Channel, Port, và Group.

### 3.2. Khởi Tạo & Reconfiguration
- `[SWS_Dio_00001]` Dio Module KHÔNG cung cấp API khởi tạo phần cứng (Port Driver đảm nhận).
- `[SWS_Dio_00002]` Port Driver cung cấp khả năng tái cấu hình hướng chân (Pin Direction) trong quá trình Runtime.

### 3.3. Dịch Vụ Ghi (DIO Write Services)
- `[SWS_Dio_00064]` Hàm Ghi hoạt động trên cả Input và Output channels.
- `[SWS_Dio_00070]` Nếu gọi hàm Ghi trên Input Channel, nó **không được gây ảnh hưởng** đến mức điện áp đầu ra vật lý.
- `[SWS_Dio_00109]` Nếu phần cứng hỗ trợ, Dio module sẽ Set/Clear latch dữ liệu đầu ra của Input Channel để khi Port Driver đổi hướng sang Output, mức điện áp mong muốn sẽ xuất hiện ngay tại chân.
- `[SWS_Dio_00119]` Nếu DET được bật và phát hiện lỗi phát triển, các hàm Write **KHÔNG ĐƯỢC** thực thi lệnh ghi phần cứng.
- `[SWS_Dio_00006]` `Dio_WriteChannel` thiết lập mức của 1 chân thành `STD_HIGH` hoặc `STD_LOW`.
- `[SWS_Dio_00007]` `Dio_WritePort` đồng thời thiết lập mức cho tất cả Output channels của Port (Bit `0` = `STD_LOW`, Bit `1` = `STD_HIGH`).
- `[SWS_Dio_00004]` `Dio_WritePort` phải bảo toàn chức năng của các Input channels thuộc Port đó.
- `[SWS_Dio_00008]` `Dio_WriteChannelGroup` ghi đồng thời một tập hợp các kênh kề nhau trong Port.
- `[SWS_Dio_00200]` `Dio_MaskedWritePort` ghi đồng thời các Output channels được chọn dựa trên Mask (Mask bit `0`: Không chọn, Mask bit `1`: Chọn).
- `[SWS_Dio_00201]` `Dio_MaskedWritePort` phải bảo toàn chức năng của các Input channels thuộc Port đó.

### 3.4. Dịch Vụ Đọc (DIO Read Services)
- `[SWS_Dio_00012]` Hàm Đọc hoạt động trên cả Input và Output channels.
- `[SWS_Dio_00011]` `Dio_ReadChannel` đọc mức của 1 DIO Channel.
- `[SWS_Dio_00013]` `Dio_ReadPort` đọc mức của tất cả kênh thuộc 1 Port.
- `[SWS_Dio_00031]` `Dio_ReadPort` trả về giá trị Port bitmask (0 = `STD_LOW`, 1 = `STD_HIGH`).
- `[SWS_Dio_00104]` Khi đọc một Port có độ rộng nhỏ hơn `Dio_PortLevelType`, hàm phải gán các bit tương ứng với các chân không tồn tại/không xác định về `0`.
- `[SWS_Dio_00014]` `Dio_ReadChannelGroup` đọc mức của 1 Channel Group.
- `[SWS_Dio_00092]` `Dio_ReadChannelGroup` thực hiện che mặt nạ (Masking) nhóm kênh.
- `[SWS_Dio_00093]` `Dio_ReadChannelGroup` thực hiện dịch bit (Shifting) sao cho giá trị trả về được dóng hàng về LSB (Right-aligned).
- `[SWS_Dio_00083]` Nếu vi điều khiển hỗ trợ đọc trực tiếp giá trị pin (Read-back), hàm Read phải trả về **mức pin vật lý thực tế** khi đọc Channel được cấu hình là Output.
- `[SWS_Dio_00084]` Nếu vi điều khiển không hỗ trợ đọc trực tiếp pin, hàm Read sẽ trả về **giá trị của thanh ghi dữ liệu đầu ra (Output Register)** khi đọc Channel cấu hình Output.

---

## 4. DANH MỤC KIỂU DỮ LIỆU (DATA TYPES)

### 4.1. Kiểu Dữ Liệu Nhập (Imported Types)
- `[SWS_Dio_00131]` Từ `Std_Types.h`:
  - `Std_ReturnType`
  - `Std_VersionInfoType`

### 4.2. Kiểu Dữ Liệu Định Nghĩa Bởi Dio (`Dio.h`)

| Tên Kiểu Dữ Liệu | Mã SWS | Kiểu Gốc (Derived From) | Miền Giá Trị / Mô Tả |
| :--- | :--- | :--- | :--- |
| `Dio_ChannelType` | `[SWS_Dio_00182]` `[SWS_Dio_00015]` `[SWS_Dio_00180]` `[SWS_Dio_00017]` | `uint` (uint8/uint16/uint32 tùy MCU) | ID số của 1 DIO Channel. Phụ thuộc triển khai phần cứng, không thể cấu hình runtime. Phải sử dụng Symbolic Name. |
| `Dio_PortType` | `[SWS_Dio_00183]` `[SWS_Dio_00018]` `[SWS_Dio_00181]` `[SWS_Dio_00020]` | `uint` (uint8/uint16/uint32 tùy MCU) | ID số của 1 DIO Port (`0 .. <số lượng port - 1>`). Không thể cấu hình runtime. Phải dùng Symbolic Name. |
| `Dio_ChannelGroupType` | `[SWS_Dio_00184]` `[SWS_Dio_00021]` `[SWS_Dio_00022]` | `struct` | Cấu trúc mô tả nhóm kênh kề nhau trong cùng Port:<br>- `mask`: `uint8/16/32` (Mặt nạ vị trí các kênh)<br>- `offset`: `uint8` (Vị trí dịch từ LSB)<br>- `port`: `Dio_PortType` (ID của Port chứa nhóm) |
| `Dio_LevelType` | `[SWS_Dio_00185]` `[SWS_Dio_00023]` | `uint8` | Mức logic chân:<br>- `STD_LOW` (`0x00`): Mức điện áp 0V<br>- `STD_HIGH` (`0x01`): Mức điện áp 3.3V / 5V |
| `Dio_PortLevelType` | `[SWS_Dio_00186]` `[SWS_Dio_00024]` `[SWS_Dio_00103]` | `uint` (uint8/uint16/uint32) | Trạng thái mức của toàn bộ Port. Kích thước kiểu dữ liệu kế thừa từ độ rộng Port lớn nhất trên MCU. |

---

## 5. PHÂN LOẠI LỖI (ERROR CLASSIFICATION)

### 5.1. Lỗi Phát Triển (Development Errors - `[SWS_Dio_91001]`)

| Tên Mã Lỗi DET | Giá Trị Mã Lỗi (Hex) | Trường Hợp Kích Hoạt Lỗi |
| :--- | :--- | :--- |
| `DIO_E_PARAM_INVALID_CHANNEL_ID` | `0x0A` | Tham số `ChannelId` truyền vào không hợp lệ với cấu hình hiện tại (`[SWS_Dio_00074]`). |
| `DIO_E_PARAM_INVALID_PORT_ID` | `0x14` | Tham số `PortId` truyền vào không hợp lệ với cấu hình hiện tại (`[SWS_Dio_00075]`). |
| `DIO_E_PARAM_INVALID_GROUP` | `0x1F` | Con trỏ `ChannelGroupIdPtr` truyền vào không hợp lệ (`[SWS_Dio_00114]`). |
| `DIO_E_PARAM_POINTER` | `0x20` | API service được gọi với con trỏ con `NULL` (`[SWS_Dio_00189]`). |

### 5.2. Các Loại Lỗi Khác
- **Runtime Errors:** Không có (There are no runtime errors).
- **Production Errors:** Không có.
- **Extended Production Errors:** Không có.
- **Security Events:** Module không báo cáo Security Events.

---

## 6. THÔNG SỐ DANH MỤC API (API SPECIFICATION)

### 6.1. `Dio_ReadChannel`
- **Mã SWS:** `[SWS_Dio_00133]`, `[SWS_Dio_00027]`, `[SWS_Dio_00074]`
- **Service ID:** `0x00`
- **Cú Pháp:** `Dio_LevelType Dio_ReadChannel (Dio_ChannelType ChannelId)`
- **Đặc Tính:** Synchronous / Reentrant
- **Tham Số Vào:** `ChannelId` (ID của DIO channel)
- **Giá Trị Trả Về:** `Dio_LevelType` (`STD_HIGH` hoặc `STD_LOW`)
- **Kiểm Tra DET:** Nếu bật DET, kiểm tra `ChannelId`. Nếu sai, báo lỗi `DIO_E_PARAM_INVALID_CHANNEL_ID` và trả về `STD_LOW`.

### 6.2. `Dio_WriteChannel`
- **Mã SWS:** `[SWS_Dio_00134]`, `[SWS_Dio_00028]`, `[SWS_Dio_00029]`, `[SWS_Dio_00079]`, `[SWS_Dio_00119]`
- **Service ID:** `0x01`
- **Cú Pháp:** `void Dio_WriteChannel (Dio_ChannelType ChannelId, Dio_LevelType Level)`
- **Đặc Tính:** Synchronous / Reentrant
- **Tham Số Vào:** `ChannelId` (ID chân), `Level` (Giá trị ghi: `STD_HIGH` hoặc `STD_LOW`)
- **Giá Trị Trả Về:** `void`
- **Kiểm Tra DET:** Kiểm tra `ChannelId`. Nếu sai, báo `DIO_E_PARAM_INVALID_CHANNEL_ID` và KHÔNG thực thi ghi.

### 6.3. `Dio_ReadPort`
- **Mã SWS:** `[SWS_Dio_00135]`, `[SWS_Dio_00031]`, `[SWS_Dio_00104]`, `[SWS_Dio_00075]`
- **Service ID:** `0x02`
- **Cú Pháp:** `Dio_PortLevelType Dio_ReadPort (Dio_PortType PortId)`
- **Đặc Tính:** Synchronous / Reentrant
- **Tham Số Vào:** `PortId` (ID của DIO Port)
- **Giá Trị Trả Về:** `Dio_PortLevelType` (Mức điện áp của tất cả các chân trong Port)
- **Kiểm Tra DET:** Kiểm tra `PortId`. Nếu sai, báo `DIO_E_PARAM_INVALID_PORT_ID` và trả về `0`.

### 6.4. `Dio_WritePort`
- **Mã SWS:** `[SWS_Dio_00136]`, `[SWS_Dio_00034]`, `[SWS_Dio_00035]`, `[SWS_Dio_00105]`, `[SWS_Dio_00108]`, `[SWS_Dio_00119]`
- **Service ID:** `0x03`
- **Cú Pháp:** `void Dio_WritePort (Dio_PortType PortId, Dio_PortLevelType Level)`
- **Đặc Tính:** Synchronous / Reentrant
- **Tham Số Vào:** `PortId` (ID của DIO Port), `Level` (Giá trị ghi vào Port)
- **Giá Trị Trả Về:** `void`
- **Kiểm Tra DET:** Kiểm tra `PortId`. Nếu sai, báo `DIO_E_PARAM_INVALID_PORT_ID` và KHÔNG thực thi ghi.

### 6.5. `Dio_ReadChannelGroup`
- **Mã SWS:** `[SWS_Dio_00137]`, `[SWS_Dio_00037]`, `[SWS_Dio_00092]`, `[SWS_Dio_00093]`, `[SWS_Dio_00114]`
- **Service ID:** `0x04`
- **Cú Pháp:** `Dio_PortLevelType Dio_ReadChannelGroup (const Dio_ChannelGroupType* ChannelGroupIdPtr)`
- **Đặc Tính:** Synchronous / Reentrant
- **Tham Số Vào:** `ChannelGroupIdPtr` (Con trỏ tới cấu trúc định nghĩa Channel Group)
- **Giá Trị Trả Về:** `Dio_PortLevelType` (Giá trị tập hợp bit kề nhau sau khi Mask và Shift về LSB)
- **Kiểm Tra DET:** Kiểm tra `ChannelGroupIdPtr != NULL`. Nếu sai, báo `DIO_E_PARAM_INVALID_GROUP` và trả về `0`.

### 6.6. `Dio_WriteChannelGroup`
- **Mã SWS:** `[SWS_Dio_00138]`, `[SWS_Dio_00039]`, `[SWS_Dio_00040]`, `[SWS_Dio_00090]`, `[SWS_Dio_00091]`, `[SWS_Dio_00114]`, `[SWS_Dio_00119]`
- **Service ID:** `0x05`
- **Cú Pháp:** `void Dio_WriteChannelGroup (const Dio_ChannelGroupType* ChannelGroupIdPtr, Dio_PortLevelType Level)`
- **Đặc Tính:** Synchronous / Reentrant
- **Tham Số Vào:** `ChannelGroupIdPtr` (Con trỏ Channel Group), `Level` (Giá trị căn lề LSB cần ghi)
- **Giá Trị Trả Về:** `void`
- **Kiểm Tra DET:** Kiểm tra `ChannelGroupIdPtr != NULL`. Nếu sai, báo `DIO_E_PARAM_INVALID_GROUP` và KHÔNG thực thi ghi.

### 6.7. `Dio_GetVersionInfo`
- **Mã SWS:** `[SWS_Dio_00139]`, `[SWS_Dio_00189]`
- **Service ID:** `0x12`
- **Cú Pháp:** `void Dio_GetVersionInfo (Std_VersionInfoType* VersionInfo)`
- **Đặc Tính:** Synchronous / Reentrant
- **Tham Số Ra:** `VersionInfo` (Con trỏ ghi thông tin phiên bản module)
- **Giá Trị Trả Về:** `void`
- **Kiểm Tra DET:** Kiểm tra `VersionInfo == NULL`. Nếu `NULL`, báo lỗi `DIO_E_PARAM_POINTER` và kết thúc không thực hiện thao tác.

---

## 7. RÀNG BUỘC PHẦN CỨNG VI ĐIỀU KHIỂN & CÁC MỤC BỊ THIẾU DỮ LIỆU

### 7.1. Ràng Buộc Phần Cứng MCU (STM32F407VG)
- Độ rộng Port tối đa của STM32F407VG là **16-bit** (GPIOA .. GPIOI). Do đó, `Dio_PortLevelType` được định nghĩa là `uint16`.
- STM32F407VG hỗ trợ đọc trực tiếp giá trị thực tế tại chân thông qua thanh ghi `IDR` (Input Data Register) và giá trị lật xuất dữ liệu qua thanh ghi `ODR` (Output Data Register). Việc ghi nguyên tố (atomic write/reset) có thể thông qua thanh ghi `BSRR` (Bit Set Reset Register).

### 7.2. Báo Cáo Thông Tin Bị Thiếu Trong Ngữ Cảnh (Truncated Context)
`[MISSING_IN_CONTEXT: Chi tiết bảng đặc tả API Dio_FlipChannel (Service ID 0x11, mã SWS SWS_Dio_00191, SWS_Dio_00192, SWS_Dio_00193) do tài liệu nạp vào bị cắt ở trang 35.]`  
`[MISSING_IN_CONTEXT: Chi tiết bảng đặc tả API Dio_MaskedWritePort (Service ID 0x13, cú pháp chi tiết tham số vào/ra) do tài liệu nạp vào bị cắt ở trang 35.]`  
`[MISSING_IN_CONTEXT: Biểu đồ chuỗi Sequence Diagrams (Chương 9) và Chi tiết tham số containers cấu hình chi tiết (Chương 10.1.2 .. 10.1.7) do ngữ cảnh tài liệu bị dừng ở trang 35.]`