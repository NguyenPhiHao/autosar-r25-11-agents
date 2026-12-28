# V-Model Prompt: SWE.1 — SRS/SWS Requirements -> Excel (`<mod>_SWE1_SWS_R25_11.xlsx`)

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **SRS / SWS PDF Excerpts (AUTOSAR Classic R25-11):**
{{CONTEXT_DATA}}

## TASK
Trích xuất toàn bộ đặc tả yêu cầu phần mềm của module `{{MODULE_NAME}}` chuẩn **AUTOSAR Classic R25-11 (`25.11.0`)**.
Trả về **DUY NHẤT 1 khối JSON hợp lệ** (không viết thêm văn bản bên ngoài ```json ... ```).

## STRICT RULES
1. Tuyệt đối không bịa API, mã hex, hoặc `SWS ID`. Nếu thiếu ghi `"[MISSING_IN_CONTEXT]"`.
2. Đảm bảo mỗi dòng trong `srs_requirements` và `apis` có `sws_id` / `srs_id` để liên kết sang SWE.2 -> SWE.6.

## JSON SCHEMA
```json
{
  "metadata": [
    {"key": "Module Name", "value": "{{MODULE_NAME}}", "sws_id": "", "notes": ""},
    {"key": "Module ID", "value": "", "sws_id": "", "notes": ""},
    {"key": "AUTOSAR Release", "value": "25.11.0", "sws_id": "", "notes": ""},
    {"key": "Dependencies", "value": "Std_Types.h, Det.h, SchM_{{MODULE_NAME}}.h", "sws_id": "", "notes": ""}
  ],
  "srs_requirements": [
    {"srs_id": "SRS_...", "title": "", "category": "Functional/Safety/Non-Functional", "description": "", "mapped_sws_ids": "", "status": "Approved"}
  ],
  "errors": [
    {"error_name": "", "category": "DET/Runtime/Transient/Extended", "hex_value": "0x..", "sws_id": "", "trigger_condition": ""}
  ],
  "types": [
    {"type_name": "", "kind": "typedef/enum/struct", "definition": "", "valid_range": "", "sws_id": ""}
  ],
  "apis": [
    {"api_name": "", "service_id": "0x..", "signature": "", "sync_async": "Synchronous", "reentrancy": "Reentrant", "config_switch": "", "det_check_order": "", "behavior": "", "sws_id": ""}
  ],
  "ecuc_config": [
    {"container": "", "parameter": "", "scope": "Pre-Compile/Link-Time/Post-Build", "data_type": "", "default_value": "", "range": "", "sws_id": ""}
  ]
}
```
