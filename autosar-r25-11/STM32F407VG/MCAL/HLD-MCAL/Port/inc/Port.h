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
 *  1.0.0   | 01/01/2026 | HaoNP  | Initial creation of High-Level Driver public interface for R25-11.
 * ====================================================================================================================
 */

#ifndef PORT_H
#define PORT_H

#ifdef __cplusplus
extern "C" {
#endif

/*====================================================================================================================
 *                                                    INCLUDES
 *====================================================================================================================*/
#include "Std_Types.h"
#include "Port_VersionInfo.h"
#include "Port_Types.h"
#include "Port_Ipc.h"
#include "Port_Cfg.h"

/*====================================================================================================================
 *                                             SOURCE FILE VERSION INFORMATION
 *====================================================================================================================*/

/*====================================================================================================================
 *                                              FILE VERSION CHECK
 *====================================================================================================================*/
#if ((PORT_AR_RELEASE_MAJOR_VERSION != 25U) || \
     (PORT_AR_RELEASE_MINOR_VERSION != 11U) || \
     (PORT_AR_RELEASE_REVISION_VERSION != 0U))
    #error "AUTOSAR Release Version mismatch in Port.h"
#endif

/*====================================================================================================================
 *                                                   LOCAL MACROS
 *====================================================================================================================*/
/**
 * @brief   Instance ID of the PORT driver module.
 */
#define PORT_INSTANCE_ID                    (0x00U)

/**
 * @brief   AUTOSAR Standard Development Error Codes (DET).
 * @implements SWS_Port_00051, SWS_Port_00087
 */
#define PORT_E_PARAM_PIN                    ((uint8)0x0AU)
#define PORT_E_DIRECTION_UNCHANGEABLE       ((uint8)0x0BU)
#define PORT_E_INIT_FAILED                  ((uint8)0x0CU)
#define PORT_E_PARAM_INVALID_MODE           ((uint8)0x0DU)
#define PORT_E_MODE_UNCHANGEABLE            ((uint8)0x0EU)
#define PORT_E_UNINIT                       ((uint8)0x0FU)
#define PORT_E_PARAM_POINTER                ((uint8)0x10U)

/**
 * @brief   Vendor-specific Development Error Codes.
 */
#define PORT_E_WRONG_CORE                   ((uint8)0x11U)
#define PORT_E_PARAM_INVALID_DIRECTION      ((uint8)0x12U)

/**
 * @brief   AUTOSAR Service IDs (API identifiers).
 */
#define PORT_SID_INIT                       ((uint8)0x00U)
#define PORT_SID_SET_PIN_DIRECTION          ((uint8)0x01U)
#define PORT_SID_REFRESH_PORT_DIRECTION     ((uint8)0x02U)
#define PORT_SID_GET_VERSION_INFO           ((uint8)0x03U)
#define PORT_SID_SET_PIN_MODE               ((uint8)0x04U)
#define PORT_SID_RESET_PIN_MODE             ((uint8)0x05U)

/**
 * @brief   Multicore abstraction macro.
 */
#if (STD_ON == PORT_MULTICORE_SUPPORT)
    #define Port_GetCoreID()                ((uint8)OsIf_GetCoreID())
#else
    #define Port_GetCoreID()                ((uint8)0UL)
#endif

/*====================================================================================================================
 *                                                  TYPEDEFS
 *====================================================================================================================*/
/**
 * @brief   Data type for the symbolic name of a port pin.
 * @implements SWS_Port_00229, SWS_Port_00013, SWS_Port_00219
 */
typedef uint8 Port_PinType;

/**
 * @brief   Different direction that a PIN can take.
 * @implements SWS_Port_00230, SWS_Port_00046, SWS_Port_00220
 */
typedef enum
{
    PORT_PIN_IN    = 0x00U,  /**< Sets port pin as input */
    PORT_PIN_OUT   = 0x01U,  /**< Sets port pin as output */
    PORT_PIN_INOUT = 0x02U   /**< Bidirectional pin mode */
} Port_PinDirectionType;

/**
 * @brief   A port pin shall have a specified mode.
 * @implements SWS_Port_00231, SWS_Port_00124, SWS_Port_00212, SWS_Port_00221
 */
typedef uint32 Port_PinModeType;

/*====================================================================================================================
 *                                          CONSTANTS AND GLOBAL VARIABLES
 *====================================================================================================================*/
#if (STD_OFF == PORT_PRECOMPILE_SUPPORT)
#define PORT_START_SEC_CONFIG_DATA_UNSPECIFIED
#include "Port_MemMap.h"

extern const Port_ConfigType Port_Config;

#define PORT_STOP_SEC_CONFIG_DATA_UNSPECIFIED
#include "Port_MemMap.h"
#endif

/*====================================================================================================================
 *                                             FUNCTION PROTOTYPES
 *====================================================================================================================*/
#define PORT_START_SEC_CODE
#include "Port_MemMap.h"

/**
 * @brief       Initializes the Port Driver module.
 * @details     Initializes all configured ports, internal state machine, and pins based on ConfigPtr.
 * @param[in]   ConfigPtr   Pointer to configuration data set.
 * @pre         None.
 * @post        Module is in PORT_STATE_INITIALIZED state.
 * @implements  SWS_Port_00140, SWS_Port_00001, SWS_Port_00002, SWS_Port_00041, SWS_Port_00055, SWS_Port_00087
 */
void Port_Init(const Port_ConfigType *ConfigPtr);

#if (STD_ON == PORT_SET_PIN_DIRECTION_API)
/**
 * @brief       Sets the port pin direction.
 * @details     Re-configures the direction of the given pin dynamically during runtime.
 * @param[in]   Pin         Pin ID whose direction is to be changed.
 * @param[in]   Direction   Target direction (PORT_PIN_IN, PORT_PIN_OUT, PORT_PIN_INOUT).
 * @pre         Port module must be initialized.
 * @implements  SWS_Port_00141, SWS_Port_00063, SWS_Port_00077, SWS_Port_00086, SWS_Port_00138
 */
void Port_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction);
#endif

#if (STD_ON == PORT_REFRESH_PORT_DIRECTION_API)
/**
 * @brief       Refreshes port direction.
 * @details     Refreshes the direction of all pins configured as direction not changeable at runtime.
 * @pre         Port module must be initialized.
 * @implements  SWS_Port_00142, SWS_Port_00060, SWS_Port_00061
 */
void Port_RefreshPortDirection(void);
#endif

#if (STD_ON == PORT_VERSION_INFO_API)
/**
 * @brief       Returns the version information of this module.
 * @param[out]  versioninfo Pointer to where to store the version information of this module.
 * @pre         versioninfo must not be NULL_PTR.
 * @implements  SWS_Port_00143, SWS_Port_00225
 */
void Port_GetVersionInfo(Std_VersionInfoType *versioninfo);
#endif

#if (STD_ON == PORT_SET_PIN_MODE_API)
/**
 * @brief       Sets the port pin mode.
 * @details     Sets the mode of a port pin dynamically during runtime.
 * @param[in]   Pin     Pin ID whose mode is to be changed.
 * @param[in]   Mode    New mode to be set on the pin.
 * @pre         Port module must be initialized.
 * @implements  SWS_Port_00145, SWS_Port_00125, SWS_Port_00223
 */
void Port_SetPinMode(Port_PinType Pin, Port_PinModeType Mode);
#endif

#if (STD_ON == PORT_RESET_PIN_MODE_API)
/**
 * @brief       Resets the port pin mode to its initial configured state.
 * @param[in]   Pin     Pin ID whose mode is to be reset.
 * @pre         Port module must be initialized.
 */
void Port_ResetPinMode(Port_PinType Pin);
#endif

#define PORT_STOP_SEC_CODE
#include "Port_MemMap.h"

#ifdef __cplusplus
}
#endif

#endif /* PORT_H */
/* EOF Port.h */
