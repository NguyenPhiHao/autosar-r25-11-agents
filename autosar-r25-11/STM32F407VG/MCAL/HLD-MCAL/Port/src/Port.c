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
 *  1.0.0   | 01/01/2026 | HaoNP  | Port HLD implementation for AUTOSAR Classic Release R25-11.
 * ====================================================================================================================
 */

/*====================================================================================================================
 *                                                    INCLUDES
 *====================================================================================================================*/
#include "Port.h"
#include "Port_VersionInfo.h"

#if (STD_ON == PORT_DEV_ERROR_DETECT)
#include "Det.h"
#endif

/*====================================================================================================================
 *                                             SOURCE FILE VERSION INFORMATION
 *====================================================================================================================*/
#define PORT_VENDOR_ID_C                    (0x0FU)
#define PORT_MODULE_ID_C                    (0x7CU)

#define PORT_AR_RELEASE_MAJOR_VERSION_C     (25U)
#define PORT_AR_RELEASE_MINOR_VERSION_C     (11U)
#define PORT_AR_RELEASE_REVISION_VERSION_C  (0U)

#define PORT_SW_MAJOR_VERSION_C             (0x01U)
#define PORT_SW_MINOR_VERSION_C             (0x00U)
#define PORT_SW_PATCH_VERSION_C             (0x00U)

/*====================================================================================================================
 *                                              FILE VERSION CHECK
 *====================================================================================================================*/
#if (PORT_VENDOR_ID_C != PORT_VENDOR_ID)
    #error "Vendor ID mismatch between Port.c and Port_VersionInfo.h"
#endif

#if (PORT_MODULE_ID_C != PORT_MODULE_ID)
    #error "Module ID mismatch between Port.c and Port_VersionInfo.h"
#endif

#if ((PORT_AR_RELEASE_MAJOR_VERSION_C != PORT_AR_RELEASE_MAJOR_VERSION) || \
     (PORT_AR_RELEASE_MINOR_VERSION_C != PORT_AR_RELEASE_MINOR_VERSION) || \
     (PORT_AR_RELEASE_REVISION_VERSION_C != PORT_AR_RELEASE_REVISION_VERSION))
    #error "AUTOSAR Release Version mismatch between Port.c and Port_VersionInfo.h"
#endif

#if ((PORT_SW_MAJOR_VERSION_C != PORT_SW_MAJOR_VERSION) || \
     (PORT_SW_MINOR_VERSION_C != PORT_SW_MINOR_VERSION) || \
     (PORT_SW_PATCH_VERSION_C != PORT_SW_PATCH_VERSION))
    #error "Software Version mismatch between Port.c and Port_VersionInfo.h"
#endif

/*====================================================================================================================
 *                                                   LOCAL MACROS
 *====================================================================================================================*/

/*====================================================================================================================
 *                                                  LOCAL TYPEDEFS
 *====================================================================================================================*/

/*====================================================================================================================
 *                                          CONSTANTS AND GLOBAL VARIABLES
 *====================================================================================================================*/
#if (STD_ON == PORT_PRECOMPILE_SUPPORT)
#define PORT_START_SEC_CONFIG_DATA_UNSPECIFIED
#include "Port_MemMap.h"

extern const Port_ConfigType Port_g_c_Config;

#define PORT_STOP_SEC_CONFIG_DATA_UNSPECIFIED
#include "Port_MemMap.h"
#endif

#define PORT_START_SEC_VAR_CLEARED_UNSPECIFIED
#include "Port_MemMap.h"

/**
 * @brief   Active configuration pointer. Keeps track of the initialization state.
 */
static const Port_ConfigType *s_ConfigPtr = NULL_PTR;

#define PORT_STOP_SEC_VAR_CLEARED_UNSPECIFIED
#include "Port_MemMap.h"

/*====================================================================================================================
 *                                             LOCAL FUNCTION PROTOTYPES
 *====================================================================================================================*/
#define PORT_START_SEC_CODE
#include "Port_MemMap.h"

static Std_ReturnType Port_ValidatePtrInit(uint8 para_CoreId_u8, const Port_ConfigType *para_Config_ptr);
static Std_ReturnType Port_ValidateInitialized(uint8 ServiceID);
static Std_ReturnType Port_ValidatePinId(Port_PinType PinID, uint8 ServiceID);

/*====================================================================================================================
 *                                                  LOCAL FUNCTIONS
 *====================================================================================================================*/

/**
 * @brief       Validates configuration pointer and multicore assignment during Port_Init.
 * @param[in]   para_CoreId_u8  Physical Core identifier executing the initialization.
 * @param[in]   para_Config_ptr Configuration pointer passed by the caller.
 * @return      E_OK: Pointer and core allocation are valid.
 *              E_NOT_OK: Parameter invalid or unallocated to current core.
 */
static Std_ReturnType Port_ValidatePtrInit(uint8 para_CoreId_u8, const Port_ConfigType *para_Config_ptr)
{
    Std_ReturnType l_ReturnStatus = E_OK;
    const Port_ConfigType *Local_ConfigPtr = para_Config_ptr;

#if (STD_ON == PORT_PRECOMPILE_SUPPORT)
    /* @implements SWS_Port_00121 */
    if (NULL_PTR != Local_ConfigPtr)
    {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
        (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_INIT, (uint8)PORT_E_INIT_FAILED);
#endif
        l_ReturnStatus = E_NOT_OK;
    }
    else
    {
        Local_ConfigPtr = &Port_g_c_Config;
    }
#else
    if (NULL_PTR == Local_ConfigPtr)
    {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
        (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_INIT, (uint8)PORT_E_INIT_FAILED);
#endif
        l_ReturnStatus = E_NOT_OK;
    }
#endif

    if ((E_OK == l_ReturnStatus) && (NULL_PTR != Local_ConfigPtr))
    {
        if (NULL_PTR == Local_ConfigPtr->CoreList_ptr)
        {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
            (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_INIT, (uint8)PORT_E_INIT_FAILED);
#endif
            l_ReturnStatus = E_NOT_OK;
        }
        else
        {
#if (STD_ON == PORT_MULTICORE_SUPPORT)
            if (0x01U != Local_ConfigPtr->CoreList_ptr[para_CoreId_u8])
            {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
                (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_INIT, (uint8)PORT_E_WRONG_CORE);
#endif
                l_ReturnStatus = E_NOT_OK;
            }
#else
            (void)para_CoreId_u8;
#endif
        }
    }

    return l_ReturnStatus;
}

/**
 * @brief       Validates whether the Port module has been successfully initialized.
 * @param[in]   ServiceID   Service identifier of the calling API.
 * @return      E_OK: Driver is initialized.
 *              E_NOT_OK: Driver is not initialized.
 */
static Std_ReturnType Port_ValidateInitialized(uint8 ServiceID)
{
    Std_ReturnType l_ReturnStatus = E_OK;

    if (NULL_PTR == s_ConfigPtr)
    {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
        (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, ServiceID, (uint8)PORT_E_UNINIT);
#else
        (void)ServiceID;
#endif
        l_ReturnStatus = E_NOT_OK;
    }

    return l_ReturnStatus;
}

/**
 * @brief       Validates that the provided Pin ID is within configured boundaries.
 * @param[in]   PinID       Port Pin symbolic name / identifier.
 * @param[in]   ServiceID   Service identifier of the calling API.
 * @return      E_OK: Pin identifier is valid.
 *              E_NOT_OK: Pin identifier is out of bounds.
 */
static Std_ReturnType Port_ValidatePinId(Port_PinType PinID, uint8 ServiceID)
{
    Std_ReturnType l_ReturnStatus = E_OK;

    if (PinID >= (Port_PinType)PORT_NUM_PINS)
    {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
        (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, ServiceID, (uint8)PORT_E_PARAM_PIN);
#else
        (void)PinID;
        (void)ServiceID;
#endif
        l_ReturnStatus = E_NOT_OK;
    }

    return l_ReturnStatus;
}

/*====================================================================================================================
 *                                                 GLOBAL FUNCTIONS
 *====================================================================================================================*/

/**
 * @brief       Initializes the Port Driver module.
 * @implements  SWS_Port_00140, SWS_Port_00001, SWS_Port_00002, SWS_Port_00041, SWS_Port_00042, SWS_Port_00055, SWS_Port_00087
 */
void Port_Init(const Port_ConfigType *ConfigPtr)
{
    const Port_ConfigType *l_ConfigPtr = ConfigPtr;
    uint8 l_CoreId_u8 = Port_GetCoreID();

    if (E_OK == Port_ValidatePtrInit(l_CoreId_u8, l_ConfigPtr))
    {
#if (STD_ON == PORT_PRECOMPILE_SUPPORT)
        l_ConfigPtr = &Port_g_c_Config;
#endif
        if ((NULL_PTR != l_ConfigPtr) && (NULL_PTR != l_ConfigPtr->PortIpcConfig_ptr))
        {
            Port_Ipc_Init(l_ConfigPtr->PortIpcConfig_ptr);
            s_ConfigPtr = l_ConfigPtr;
        }
        else
        {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
            (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_INIT, (uint8)PORT_E_INIT_FAILED);
#endif
        }
    }
}

#if (STD_ON == PORT_SET_PIN_DIRECTION_API)
/**
 * @brief       Sets the port pin direction.
 * @implements  SWS_Port_00141, SWS_Port_00063, SWS_Port_00077, SWS_Port_00086, SWS_Port_00138
 */
void Port_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction)
{
    Std_ReturnType l_ValidationStatus;
    uint8 l_ErrorStatus = (uint8)E_OK;

    l_ValidationStatus = Port_ValidateInitialized(PORT_SID_SET_PIN_DIRECTION);
    if (E_OK == l_ValidationStatus)
    {
        l_ValidationStatus = Port_ValidatePinId(Pin, PORT_SID_SET_PIN_DIRECTION);
        if (E_OK == l_ValidationStatus)
        {
            l_ErrorStatus = Port_Ipc_SetPinDirection(Pin, Direction);
            if ((uint8)E_OK != l_ErrorStatus)
            {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
                (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_SET_PIN_DIRECTION, l_ErrorStatus);
#endif
            }
        }
    }
}
#endif

#if (STD_ON == PORT_REFRESH_PORT_DIRECTION_API)
/**
 * @brief       Refreshes port direction.
 * @implements  SWS_Port_00142, SWS_Port_00060, SWS_Port_00061
 */
void Port_RefreshPortDirection(void)
{
    if (E_OK == Port_ValidateInitialized(PORT_SID_REFRESH_PORT_DIRECTION))
    {
        (void)Port_Ipc_RefreshPortDirection();
    }
}
#endif

#if (STD_ON == PORT_VERSION_INFO_API)
/**
 * @brief       Returns the version information of this module.
 * @implements  SWS_Port_00143, SWS_Port_00225
 */
void Port_GetVersionInfo(Std_VersionInfoType *versioninfo)
{
    if (NULL_PTR == versioninfo)
    {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
        (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_GET_VERSION_INFO, (uint8)PORT_E_PARAM_POINTER);
#endif
    }
    else
    {
        versioninfo->vendorID         = (uint16)PORT_VENDOR_ID;
        versioninfo->moduleID         = (uint16)PORT_MODULE_ID;
        versioninfo->sw_major_version = (uint8)PORT_SW_MAJOR_VERSION;
        versioninfo->sw_minor_version = (uint8)PORT_SW_MINOR_VERSION;
        versioninfo->sw_patch_version = (uint8)PORT_SW_PATCH_VERSION;
    }
}
#endif

#if (STD_ON == PORT_SET_PIN_MODE_API)
/**
 * @brief       Sets the port pin mode.
 * @implements  SWS_Port_00145, SWS_Port_00125, SWS_Port_00223
 */
void Port_SetPinMode(Port_PinType Pin, Port_PinModeType Mode)
{
    Std_ReturnType l_ValidationStatus;
    uint8 l_ErrorStatus = (uint8)E_OK;

    l_ValidationStatus = Port_ValidateInitialized(PORT_SID_SET_PIN_MODE);
    if (E_OK == l_ValidationStatus)
    {
        l_ValidationStatus = Port_ValidatePinId(Pin, PORT_SID_SET_PIN_MODE);
        if (E_OK == l_ValidationStatus)
        {
            l_ErrorStatus = Port_Ipc_SetPinMode(Pin, (uint32)Mode);
            if ((uint8)E_OK != l_ErrorStatus)
            {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
                (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_SET_PIN_MODE, l_ErrorStatus);
#endif
            }
        }
    }
}
#endif

#if (STD_ON == PORT_RESET_PIN_MODE_API)
/**
 * @brief       Resets the port pin mode to its initial state.
 */
void Port_ResetPinMode(Port_PinType Pin)
{
    Std_ReturnType l_ValidationStatus;
    uint8 l_ErrorStatus = (uint8)E_OK;

    l_ValidationStatus = Port_ValidateInitialized(PORT_SID_RESET_PIN_MODE);
    if (E_OK == l_ValidationStatus)
    {
        l_ValidationStatus = Port_ValidatePinId(Pin, PORT_SID_RESET_PIN_MODE);
        if (E_OK == l_ValidationStatus)
        {
            l_ErrorStatus = Port_Ipc_ReSetPinMode(Pin);
            if ((uint8)E_OK != l_ErrorStatus)
            {
#if (STD_ON == PORT_DEV_ERROR_DETECT)
                (void)Det_ReportError((uint16)PORT_MODULE_ID, (uint8)PORT_INSTANCE_ID, (uint8)PORT_SID_RESET_PIN_MODE, l_ErrorStatus);
#endif
            }
        }
    }
}
#endif

#define PORT_STOP_SEC_CODE
#include "Port_MemMap.h"

/* EOF Port.c */
