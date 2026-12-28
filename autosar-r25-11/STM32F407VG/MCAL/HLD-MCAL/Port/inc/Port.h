/**
 * ====================================================================================================================
 * Project Name     : AUTOSAR MCAL
 * Microcontrollers : STM32F407VG
 * Technical Ref    : AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)
 * File Name        : Port.h
 * Module           : Port
 * Author           : HaoNP
 * Company          : H-Car Autosar Technology Inc.
 * ====================================================================================================================
 * @file    Port.h
 * @brief   Public API header of AUTOSAR Classic R25-11 Port Driver.
 * ====================================================================================================================
 */

#ifndef PORT_H
#define PORT_H

#ifdef __cplusplus
extern "C" {
#endif

/* ====================================================================================================================
 *                                                 INCLUDES
 * ==================================================================================================================== */
#include "Std_Types.h"
#include "Port_VersionInfo.h"
#include "Port_Cfg.h"
#include "Port_Types.h"
#include "Port_Ipc.h"

/* ====================================================================================================================
 *                                            MACROS & CONSTANTS
 * ==================================================================================================================== */

/** @brief Instance ID of Port module */
#define PORT_INSTANCE_ID                   ((uint8)0x00U)

/* -------------------------------- Service IDs (SWS Chapter 8.3) -------------------------------- */
/** @brief Service ID for Port_Init */
#define PORT_SID_INIT                      ((uint8)0x00U)
/** @brief Service ID for Port_SetPinDirection */
#define PORT_SID_SET_PIN_DIRECTION         ((uint8)0x01U)
/** @brief Service ID for Port_RefreshPortDirection */
#define PORT_SID_REFRESH_PORT_DIRECTION    ((uint8)0x02U)
/** @brief Service ID for Port_GetVersionInfo */
#define PORT_SID_GET_VERSION_INFO          ((uint8)0x03U)
/** @brief Service ID for Port_SetPinMode */
#define PORT_SID_SET_PIN_MODE              ((uint8)0x04U)
/** @brief Service ID for Port_ResetPinMode */
#define PORT_SID_RESET_PIN_MODE            ((uint8)0x05U)

/* ----------------------------- Development Errors (DET) (SWS Chapter 7.1) ---------------------- */
/** @brief Invalid Port Pin ID requested */
#define PORT_E_PARAM_PIN                   ((uint8)0x0AU)
/** @brief Port Pin Direction not configured as changeable */
#define PORT_E_DIRECTION_UNCHANGEABLE      ((uint8)0x0BU)
/** @brief Port_Init service called with wrong parameter */
#define PORT_E_INIT_FAILED                 ((uint8)0x0CU)
/** @brief Port Pin Mode passed is not valid */
#define PORT_E_PARAM_INVALID_MODE          ((uint8)0x0DU)
/** @brief Port Pin Mode not configured as changeable */
#define PORT_E_MODE_UNCHANGEABLE           ((uint8)0x0EU)
/** @brief API service used without module initialization */
#define PORT_E_UNINIT                      ((uint8)0x0FU)
/** @brief API called with a NULL Pointer parameter */
#define PORT_E_PARAM_POINTER               ((uint8)0x10U)
/** @brief API called from wrong core */
#define PORT_E_WRONG_CORE                  ((uint8)0x11U)
/** @brief API called with invalid direction parameter */
#define PORT_E_PARAM_INVALID_DIRECTION     ((uint8)0x12U)

/* ====================================================================================================================
 *                                           GLOBAL FUNCTION PROTOTYPES
 * ==================================================================================================================== */

#define PORT_START_SEC_CODE
#include "Port_MemMap.h"

/**
 * @brief       Initializes the Port Driver module.
 * @details     Initializes all configured port pins according to the configuration pointer.
 * @param[in]   ConfigPtr Pointer to configuration data structure.
 * @pre         None.
 * @implements  SWS_Port_00140, SWS_Port_00001, SWS_Port_00002, SWS_Port_00055, SWS_Port_00078
 */
void Port_Init(const Port_ConfigType *ConfigPtr);

#if (PORT_SET_PIN_DIRECTION_API == STD_ON)
/**
 * @brief       Sets the port pin direction during runtime.
 * @details     Configures the selected pin to be input or output.
 * @param[in]   Pin       Pin ID.
 * @param[in]   Direction Pin direction to set (PORT_PIN_IN or PORT_PIN_OUT).
 * @pre         Port module must be initialized.
 * @implements  SWS_Port_00141, SWS_Port_00063, SWS_Port_00138
 */
void Port_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction);
#endif /* (PORT_SET_PIN_DIRECTION_API == STD_ON) */

/**
 * @brief       Refreshes port direction.
 * @details     Refreshes the direction of all pins configured as unchangeable.
 * @pre         Port module must be initialized.
 * @implements  SWS_Port_00142, SWS_Port_00060, SWS_Port_00061
 */
void Port_RefreshPortDirection(void);

#if (PORT_VERSION_INFO_API == STD_ON)
/**
 * @brief       Returns the version information of this module.
 * @param[out]  versioninfo Pointer to where to store the version information.
 * @implements  SWS_Port_00143, SWS_Port_00225
 */
void Port_GetVersionInfo(Std_VersionInfoType *versioninfo);
#endif /* (PORT_VERSION_INFO_API == STD_ON) */

#if (PORT_SET_PIN_MODE_API == STD_ON)
/**
 * @brief       Sets the port pin mode during runtime.
 * @param[in]   Pin  Pin ID.
 * @param[in]   Mode Mode to set.
 * @pre         Port module must be initialized.
 * @implements  SWS_Port_00145, SWS_Port_00125, SWS_Port_00223
 */
void Port_SetPinMode(Port_PinType Pin, Port_PinModeType Mode);

/**
 * @brief       Resets the port pin mode back to its initial configured mode.
 * @param[in]   Pin  Pin ID.
 * @pre         Port module must be initialized.
 */
void Port_ResetPinMode(Port_PinType Pin);
#endif /* (PORT_SET_PIN_MODE_API == STD_ON) */

#define PORT_STOP_SEC_CODE
#include "Port_MemMap.h"

#ifdef __cplusplus
}
#endif

#endif /* PORT_H */
