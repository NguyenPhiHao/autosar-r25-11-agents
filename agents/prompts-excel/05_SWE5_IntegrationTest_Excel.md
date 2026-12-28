# V-Model Prompt: SWE.5 — Integration Test Spec -> Excel (`<mod>_SWE5_IntegrationTest_R25_11.xlsx`)

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **SWE.2 SAD + Generated 3-Layer MCAL Code:**
{{CONTEXT_DATA}}

## TASK
Thiết kế bộ **Integration Test Specification (ASPICE SWE.5)** kiểm chứng phối hợp giữa **`HLD-MCAL` ↔ `IPC_MCAL` ↔ `IP_MCAL` ↔ `Config`** và tương tác phần cứng **STM32F407VG** (đối chiếu trực tiếp SAD — SWE.2).
Trả về **DUY NHẤT 1 khối JSON hợp lệ**.

## JSON SCHEMA
```json
{
  "integration_scenarios": [
    {
      "it_id": "IT_{{MODULE_NAME}}_001",
      "interfaces_tested": "HLD->IPC->IP",
      "sad_component": "",
      "scenario_description": "",
      "preconditions": "",
      "steps": "",
      "expected_hw_state": "",
      "pass_criteria": "",
      "env": "Host/On-Target STM32F407VG",
      "status": "Planned"
    }
  ],
  "on_target_smoke_tests": [
    {"smoke_id": "SMK_001", "peripheral_pin_or_reg": "", "action": "", "observable_result": "", "status": "Planned"}
  ]
}
```
