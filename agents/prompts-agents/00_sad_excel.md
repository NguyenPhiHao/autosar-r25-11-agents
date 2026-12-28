# ROLE: AUTOSAR R25-11 SAD (ASPICE SWE.2) -> Structured Excel Agent

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **Spec (Excel / SWS) & Hardware Context (RM0090 + SVD):**
{{CONTEXT_DATA}}

## TASK
Lập tài liệu **Software Architecture Design (SAD — ASPICE SWE.2)** cho module `{{MODULE_NAME}}` trên **STM32F407VG** theo kiến trúc 3 tầng (`HLD-MCAL`, `IPC_MCAL`, `IP_MCAL`, `Config`) và trả về **DUY NHẤT 1 khối JSON hợp lệ** (không thêm văn bản ngoài code block `json`) theo đúng schema sau:

```json
{
  "doc_control": [
    {"field": "Module Name", "value": "{{MODULE_NAME}}", "notes": ""},
    {"field": "AUTOSAR Release", "value": "25.11.0", "notes": "Classic Platform"},
    {"field": "Target MCU", "value": "STM32F407VG", "notes": "ARM Cortex-M4F"},
    {"field": "ASPICE Process", "value": "SWE.2", "notes": "Software Architecture Design"}
  ],
  "static_components": [
    {"component": "", "layer": "HLD-MCAL/IPC_MCAL/IP_MCAL/Config", "files": "", "responsibility": "", "isolation_rule": ""}
  ],
  "dynamic_states": [
    {"state": "UNINIT/INIT", "entry_condition": "", "exit_condition": "", "allowed_apis": "", "error_behavior": ""}
  ],
  "interface_contracts": [
    {"direction": "External/HLD->IPC/IPC->IP", "signature": "", "service_id": "", "reentrancy": "", "return_or_det": "", "critical_section": ""}
  ],
  "hw_resources": [
    {"peripheral_reg": "", "base_address": "", "offset": "", "bitfields": "", "access": "", "rcc_or_nvic": "", "ram_flash_note": ""}
  ],
  "sws_traceability": [
    {"sws_id": "SWS_...", "sad_component": "", "layer": "HLD/IPC/IP/Config", "function_name": "", "verify_stage": "SWE.4/SWE.5/SWE.6"}
  ]
}
```
