# BÁO CÁO TRÍCH XUẤT CẤU HÌNH ECUC (AUTOSAR PORT DRIVER R24-11 / R25-11 SPECIFICATION)

---

## 1. TỔNG QUAN VỀ MODULE & BIẾN THỂ CẤU HÌNH (MODULE OVERVIEW & VARIANTS)

- **Module Name:** `Port`
- **Module ID / ECUC ID:** `[ECUC_Port_00135]`
- **Description:** Configuration of the Port module.
- **Post-Build Variant Support:** `true`
- **Supported Config Variants:**
  - `VARIANT-PRE-COMPILE`
  - `VARIANT-POST-BUILD`
- **Partitioning Requirement:**
  - `[SWS_Port_00232]`: Driver PORT phải từ chối cấu hình với phân vùng (partition mappings) không được hỗ trợ bởi bản cài đặt.

---

## 2. CÂY CẤU TRÚC CONTAINER ECUC (ECUC CONTAINER HIERARCHY)

```
Port [ECUC_Port_00135] (1)
 ├── PortGeneral [ECUC_Port_...] (1) -> [TRUNCATED]
 └── PortConfigSet [ECUC_Port_00121] (1)
      └── PortContainer [ECUC_Port_00122] (1..*)
           └── PortPin [ECUC_Port_...] (1..*) -> [TRUNCATED]
```

---

## 3. CHI TIẾT CẤU HÌNH CONTAINERS & PARAMETERS (TRÍCH XUẤT TỪ CHAPTER 10)

### 3.1 Container: `PortConfigSet`
- **ECUC ID:** `[ECUC_Port_00121]`
- **Parent Container:** `Port`
- **Multiplicity:** 1
- **Description:** Container này chứa các tham số cấu hình và container con của module AUTOSAR Port.
- **Included Containers:**
  - `PortContainer` (Multiplicity: `1..*`)

---

### 3.2 Container: `PortContainer`
- **ECUC ID:** `[ECUC_Port_00122]`
- **Parent Container:** `PortConfigSet`
- **Multiplicity:** `1..*`
- **Description:** Container gom nhóm các `PortPin`.
- **Included Parameters:**
  
  #### 1. `PortNumberOfPortPins`
  - **ECUC ID:** `[ECUC_Port_00124]`
  - **Description:** Số lượng `PortPin` được chỉ định trong `PortContainer` này.
  - **Type:** `EcucIntegerParamDef`
  - **Range:** `1 .. 65535`
  - **Multiplicity:** 1
  - **Post-Build Variant Value:** `false`
  - **Scope:** `local`
  - **Configuration Class:**
    - Pre-compile time: **X (All Variants)**
    - Link time: `--`
    - Post-build time: `--`

- **Included Containers:**
  - `PortPin` (Multiplicity: `1..*`)

---

### 3.3 Container: `PortGeneral`
- **Parent Container:** `Port`
- **Multiplicity:** 1
- **Description:** Chứa các tham số cấu hình dùng chung toàn module PORT.
- **Status trong ngữ cảnh:** Tham chiếu từ Figure 10.1 và Table of Contents.
- **[MISSING_IN_CONTEXT: Chi tiết bảng EcucParamConfContainerDef của PortGeneral và các tham số như PortDevErrorDetect, PortSetPinDirectionApi, PortSetPinModeApi, PortVersionInfoApi bị cắt do tài liệu bị truncate từ trang 35.]**

---

### 3.4 Container: `PortPin`
- **Parent Container:** `PortContainer`
- **Multiplicity:** `1..*`
- **Description:** Cấu hình chi tiết cho từng Port Pin độc lập.
- **Enumeration Literals cho `PortPinMode` (Trích xuất từ Figure 10.2 - Page 35):**
  - `PORT_PIN_MODE_DIO`
  - `PORT_PIN_MODE_ADC`
  - `PORT_PIN_MODE_PWM`
  - `PORT_PIN_MODE_SPI`
  - `PORT_PIN_MODE_ICU`
  - `PORT_PIN_MODE_CAN`
  - `PORT_PIN_MODE_LIN`
  - `PORT_PIN_MODE_FLEXRAY`
  - `PORT_PIN_MODE_DIO_GPT`
  - `PORT_PIN_MODE_DIO_WDG`
  - `PORT_PIN_MODE_MEM`
- **Status trong ngữ cảnh:** Tham chiếu từ Figure 10.2 và Section 7/8.
- **[MISSING_IN_CONTEXT: Chi tiết bảng EcucParamConfContainerDef của PortPin và các tham số chi tiết (như PortPinId, PortPinDirection, PortPinDirectionChangeable, PortPinInitialMode, PortPinLevelValue, PortPinModeChangeable, v.v.) bị cắt từ trang 36 đến trang 44.]**

---

## 4. PHÂN LOẠI THEO THỜI DIỂM CẤU HÌNH (CONFIGURATION CLASS CLASSIFICATION)

### 4.1 Pre-Compile Time (Sinh file `<Module>_Cfg.h`)
- `PortNumberOfPortPins` `[ECUC_Port_00124]` (Value Config Class: Pre-Compile cho tất cả các biến thể).
- **[MISSING_IN_CONTEXT: Các công tắc Pre-processor thuộc PortGeneral (ví dụ: PortSetPinDirectionApi, PortVersionInfoApi, PortSetPinModeApi) không có bảng EcucParamDef đầy đủ trong ngữ cảnh được nạp từ trang 35.]**

### 4.2 Link-Time (Sinh file `<Module>_Lcfg.c`)
- Không có tham số Link-Time được xác định trong phần tài liệu không bị cắt.

### 4.3 Post-Build Time (Sinh file `<Module>_PBcfg.c`)
- **[MISSING_IN_CONTEXT: Các tham số cấu hình mảng Pin Post-Build thuộc PortPin bị cắt từ trang 36-44.]**

---

## 5. NHẬT KÝ THIẾU DỮ LIỆU TÀI LIỆU (MISSING CONTEXT LOG)

- `[MISSING_IN_CONTEXT: Chi tiết đầy đủ của Container ECUC PortGeneral (ECUC_Port_00123) bao gồm PortDevErrorDetect, PortSetPinDirectionApi, PortSetPinModeApi, PortVersionInfoApi do tài liệu bị cắt tại trang 35.]`
- `[MISSING_IN_CONTEXT: Bảng định nghĩa chi tiết ECUC Container PortPin (ECUC_Port_00125) và các parameters bên trong (PortPinId, PortPinDirection, PortPinDirectionChangeable, PortPinInitialMode, PortPinLevelValue, PortPinModeChangeable, SlewRate, Pull-up/Pull-down, Output Drive Type) do tài liệu bị cắt tại trang 35.]`
- `[MISSING_IN_CONTEXT: Section 10.3 Constraints và Section 10.4 Published Information do tài liệu bị cắt tại trang 35.]`