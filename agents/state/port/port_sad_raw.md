```json
{
  "doc_control": [
    {"field": "Module Name", "value": "Port", "notes": ""},
    {"field": "AUTOSAR Release", "value": "25.11.0", "notes": "Classic Platform"},
    {"field": "Target MCU", "value": "STM32F407VG", "notes": "ARM Cortex-M4F"},
    {"field": "ASPICE Process", "value": "SWE.2", "notes": "Software Architecture Design"}
  ],
  "static_components": [
    {
      "component": "Port_HLD",
      "layer": "HLD-MCAL",
      "files": "Port.c, Port.h",
      "responsibility": "Public API implementation, DET validation, State machine management, SchM integration.",
      "isolation_rule": "No direct register access; must call IPC layer."
    },
    {
      "component": "Port_IPC",
      "layer": "IPC_MCAL",
      "files": "Port_Ipc.c, Port_Ipc.h",
      "responsibility": "Mapping AUTOSAR configuration structures to hardware-specific register bitfields.",
      "isolation_rule": "No DET/SchM calls; pure logic translation."
    },
    {
      "component": "Port_IP",
      "layer": "IP_MCAL",
      "files": "Port_Reg.h, Port_Hw.c",
      "responsibility": "Direct register manipulation (GPIOx_MODER, OTYPER, etc.) on STM32F407VG.",
      "isolation_rule": "No AUTOSAR types; uses raw register addresses and bitmasks."
    },
    {
      "component": "Port_Config",
      "layer": "Config",
      "files": "Port_Cfg.h, Port_PBcfg.c",
      "responsibility": "Static configuration data and pre-compile switches.",
      "isolation_rule": "Read-only data structures."
    }
  ],
  "dynamic_states": [
    {
      "state": "PORT_UNINIT",
      "entry_condition": "Power-on reset",
      "exit_condition": "Port_Init() success",
      "allowed_apis": "Port_Init, Port_GetVersionInfo",
      "error_behavior": "Return PORT_E_UNINIT for all other APIs"
    },
    {
      "state": "PORT_INIT",
      "entry_condition": "Port_Init() success",
      "exit_condition": "None (Driver remains active)",
      "allowed_apis": "All",
      "error_behavior": "DET reporting for invalid parameters"
    }
  ],
  "interface_contracts": [
    {
      "direction": "HLD->IPC",
      "signature": "void Port_Ipc_SetPinMode(uint8 PortIdx, uint8 PinIdx, uint8 Mode)",
      "service_id": "0x04",
      "reentrancy": "Reentrant",
      "return_or_det": "DET: PORT_E_PARAM_INVALID_MODE",
      "critical_section": "SchM_Enter_Port_ExclusiveArea"
    },
    {
      "direction": "IPC->IP",
      "signature": "void Port_Hw_WriteRegister(uint32 Addr, uint32 Mask, uint32 Value)",
      "service_id": "N/A",
      "reentrancy": "Non-Reentrant",
      "return_or_det": "None",
      "critical_section": "None (Atomic write assumed)"
    }
  ],
  "hw_resources": [
    {
      "peripheral_reg": "GPIOx_MODER",
      "base_address": "0x40020000",
      "offset": "0x00",
      "bitfields": "MODERy[1:0]",
      "access": "Read-Write",
      "rcc_or_nvic": "RCC_AHB1ENR",
      "ram_flash_note": "Registers mapped to AHB1 bus"
    },
    {
      "peripheral_reg": "GPIOx_AFRL/H",
      "base_address": "0x40020000",
      "offset": "0x20/0x24",
      "bitfields": "AFRy[3:0]",
      "access": "Read-Write",
      "rcc_or_nvic": "RCC_AHB1ENR",
      "ram_flash_note": "Multiplexer control"
    }
  ],
  "sws_traceability": [
    {"sws_id": "SWS_Port_00140", "sad_component": "Port_HLD", "layer": "HLD", "function_name": "Port_Init", "verify_stage": "SWE.6"},
    {"sws_id": "SWS_Port_00145", "sad_component": "Port_HLD", "layer": "HLD", "function_name": "Port_SetPinMode", "verify_stage": "SWE.6"}
  ]
}
```