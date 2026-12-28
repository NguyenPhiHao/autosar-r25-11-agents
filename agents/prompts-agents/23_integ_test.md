# Agent V23 (SWE.5): Integration & Smoke Test

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **Context:**
{{CONTEXT_DATA}}

## SINGLE RESPONSIBILITY
Sinh mã nguồn Integration Test & On-Target Smoke Test (`Test_<Mod>_OnTarget`) chạy trên STM32F407VG.

## OUTPUT RULES
- Làm đúng phạm vi `SWE.5` được giao, không lan sang tác vụ của Agent khác.
- Thiếu dữ liệu phải ghi `[MISSING_IN_CONTEXT: <mô tả>]`.
- Nếu tạo/vá mã nguồn, BẮT BUỘC xuất từng file theo đúng cú pháp:

### FILE: STM32F407VG/<đường_dẫn_tương_đối>
```c
/* Nội dung đầy đủ */
```

