# V-Model Prompt: SWE.2 — Software Architecture Design -> Excel (`<mod>_SWE2_SAD_R25_11.xlsx`)

## INPUTS
- **Target Module:** {{MODULE_NAME}}
- **SWE.1 Excel Spec + RM0090 + STM32F407.svd:**
{{CONTEXT_DATA}}

## TASK
Thiết kế **Software Architecture Design (SAD — ASPICE SWE.2)** 3 tầng (`HLD-MCAL`, `IPC_MCAL`, `IP_MCAL`, `Config`) cho `{{MODULE_NAME}}` trên **STM32F407VG**.
Trả về **DUY NHẤT 1 khối JSON hợp lệ** (không thêm giải thích bên ngoài ```json ... ```).

## JSON SCHEMA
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
