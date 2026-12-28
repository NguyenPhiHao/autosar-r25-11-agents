/**
 * ====================================================================================================================
 *  Project Name        : AUTOSAR MCAL
 *  Microcontrollers    : STM32F407VG
 *  Technical Reference : AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)
 *  Author              : HaoNP
 *  Company             : H-Car Autosar Technology Inc.
 * ====================================================================================================================
 *  REVISION CONTROL HISTORY
 *  -------------------------------------------------------------------------------------------------------------------
 *  Version | Date       | Author | Change Description
 *  -------------------------------------------------------------------------------------------------------------------
 *  1.0.0   | 01/01/2026 | HaoNP  | Initial creation for AUTOSAR Classic R25-11 Port Types.
 * ====================================================================================================================
 */

#ifndef PORT_TYPES_H
#define PORT_TYPES_H

#ifdef __cplusplus
extern "C" {
#endif

/*====================================================================================================================
 *                                                    INCLUDES
 *====================================================================================================================*/
#include "Std_Types.h"
#include "Port_Ipc_Types.h"

/*====================================================================================================================
 *                                             SOURCE FILE VERSION INFORMATION
 *====================================================================================================================*/

/*====================================================================================================================
 *                                              FILE VERSION CHECK
 *====================================================================================================================*/

/*====================================================================================================================
 *                                                   LOCAL MACROS
 *====================================================================================================================*/

/*====================================================================================================================
 *                                                  TYPEDEFS
 *====================================================================================================================*/

/**
 * @brief   Driver internal initialization state.
 */
typedef enum
{
    PORT_STATE_UNINITIALIZED = 0x00U,
    PORT_STATE_INITIALIZED   = 0x01U
} Port_ModuleStateType;

/**
 * @brief   Type of the external data structure containing the initialization data for the PORT Driver.
 * @details Covers overall configuration set including core index mapping and IPC configuration pointer.
 * @implements SWS_Port_00072, SWS_Port_00073, SWS_Port_00228
 */
typedef struct
{
    const Port_Ipc_ConfigType *PortIpcConfig_ptr;  /**< Pointer to Port IPC hardware configuration set */
    const uint8               *CoreList_ptr;       /**< Pointer to Core allocation map */
} Port_ConfigType;

#ifdef __cplusplus
}
#endif

#endif /* PORT_TYPES_H */
/* EOF Port_Types.h */
