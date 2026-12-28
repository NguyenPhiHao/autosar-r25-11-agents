# Prompt sinh file: `Dio_VersionInfo.h` (HLD-MCAL — Module `Dio` — AUTOSAR R25-11)

## Target Output Path
`STM32F407VG/MCAL/00_MCAL-HLD/Dio/include/Dio_VersionInfo.h`

## 1. Quy chuẩn chung
- Giữ nguyên khung Header Banner chuẩn dự án (`Project Name: AUTOSAR MCAL`, `Microcontrollers: STM32F407VG`, `Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)`, `Author: HaoNP`, `Company: H-Car Autosar Technology Inc.`).
- Giữ đầy đủ phân khu comment chuẩn, bọc code/data bằng `MemMap.h` (hoặc `Dio_MemMap.h`), hỗ trợ `extern "C"` và include guard.
- Đối chiếu toàn bộ yêu cầu `[SWS_Dio_XXXXX]` từ `agents/state/dio/01_spec_r25_11.md` và thanh ghi STM32F407VG từ `02_hw_arch.md`.

## 2. Dependencies (`#include`)
- (Không có)

## 3. Macros & Constants chính
- `DIO_MODULE_ID` = `120U`
- `DIO_VENDOR_ID` = `15U`
- `DIO_AR_RELEASE_MAJOR_VERSION` = `4U`
- `DIO_AR_RELEASE_MINOR_VERSION` = `4U`
- `DIO_AR_RELEASE_REVISION_VERSION` = `0U`
- `DIO_SW_MAJOR_VERSION` = `1U`
- `DIO_SW_MINOR_VERSION` = `0U`
- `DIO_SW_PATCH_VERSION` = `0U`

## 4. Kiểu dữ liệu (`typedef`)
- (Không có)

## 5. Hàm cần cài đặt / khai báo
- (Không có)

## 6. Nâng cấp lên R25-11 & Lỗi bản cũ bắt buộc sửa
- Nâng cấp phiên bản AUTOSAR từ `4.4.0` lên **R25-11** (`25U, 11U, 0U`).
