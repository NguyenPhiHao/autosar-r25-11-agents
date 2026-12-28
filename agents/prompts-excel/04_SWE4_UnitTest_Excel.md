# V-Model Prompt: SWE.4 — Unit Verification & Test Spec -> Excel (`<mod>_SWE4_UnitTest_R25_11.xlsx`)

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **SWE.1 Spec + SWE.3 SDD + Generated C/H Code:**
{{CONTEXT_DATA}}

## TASK
Thiết kế bộ **Unit Test Specification (ASPICE SWE.4)** bao phủ toàn bộ hàm Public API và hàm static quan trọng (Happy Path, DET Error Path, Boundary Values, NULL_PTR, State Errors).
Trả về **DUY NHẤT 1 khối JSON hợp lệ**.

## JSON SCHEMA
```json
{
  "unit_test_cases": [
    {
      "tc_id": "UT_{{MODULE_NAME}}_001",
      "target_function": "",
      "category": "Normal/DET/Boundary/NullPtr/State",
      "preconditions": "",
      "inputs": "",
      "mock_setup": "",
      "expected_return": "",
      "expected_det": "",
      "sws_id": "",
      "status": "Planned"
    }
  ],
  "mock_stubs": [
    {"mock_function": "", "owner_module": "Det/Dem/SchM/Mcu/IPC/IP", "stub_behavior": "", "used_by_tcs": ""}
  ],
  "static_check_checklist": [
    {"check_id": "SC_001", "category": "AUTOSAR R25-11/MISRA/HW Safety", "item": "", "target_file": "", "status": "Pending"}
  ]
}
```
