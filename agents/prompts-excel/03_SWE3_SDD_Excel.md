# V-Model Prompt: SWE.3 — Software Detailed Design -> Excel (`<mod>_SWE3_SDD_R25_11.xlsx`)

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **SWE.1 Spec + SWE.2 SAD Context:**
{{CONTEXT_DATA}}

## TASK
Lập thiết kế chi tiết từng hàm (SDD — ASPICE SWE.3) đủ rõ để Agent Codegen (`A12`–`A15`) sinh code C sạch MISRA ngay không cần đoán.
Trả về **DUY NHẤT 1 khối JSON hợp lệ** (không thêm giải thích bên ngoài ```json ... ```).

## JSON SCHEMA
```json
{
  "file_design": [
    {"layer": "HLD-MCAL/IPC_MCAL/IP_MCAL/Config", "file_path": "STM32F407VG/...", "includes": "", "memmap_sections": "", "purpose": ""}
  ],
  "function_units": [
    {
      "unit_id": "SDD_001",
      "layer": "HLD/IPC/IP",
      "file_name": "",
      "function_name": "",
      "visibility": "public/static",
      "signature": "",
      "preconditions": "",
      "step_by_step_logic": "",
      "error_handling": "",
      "return_values": "",
      "sws_id": ""
    }
  ],
  "data_structures": [
    {"name": "", "layer": "", "storage_class": "static/extern/const", "fields_or_type": "", "init_value": "", "critical_section": ""}
  ],
  "misra_constraints": [
    {"rule_id": "MISRA C:2012", "target_file_or_fn": "", "requirement": "", "verification": "Static Audit / Compiler"}
  ]
}
```
