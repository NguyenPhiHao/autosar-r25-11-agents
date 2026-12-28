/**
 * ====================================================================================================================
 * Project Name     : AUTOSAR MCAL
 * Microcontrollers : STM32F407VG
 * Technical Ref    : AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)
 * File Name        : Port.c
 * Module           : Port
 * Author           : HaoNP
 * Company          : H-Car Autosar Technology Inc.
 * ====================================================================================================================
 * @file    Port.c
 * @brief   High-Level Driver (HLD-MCAL) source implementation for Port Module.
 * ====================================================================================================================
 */

/* ====================================================================================================================
 *                                                 INCLUDES
 * ==================================================================================================================== */
#include "Port.h"
#include "Port_VersionInfo.h"
#include "SchM_Port.h"

#if (PORT_DEV_ERROR_DETECT == STD_ON)
#include "Det.h"
#endif

/* ====================================================================================================================
 *                                         VERSION CHECK COMPLIANCE
 * ==================================================================================================================== */
#define PORT_VENDOR_ID_C                   (0x000FU)
#define PORT_MODULE_ID_C                   (0x007CU)
#define PORT_AR_RELEASE_MAJOR_VERSION_C    (25U)
#define PORT_AR_RELEASE_MINOR_VERSION_C    (11U)
#define PORT_AR_RELEASE_REVISION_VERSION_C (0U)
#define PORT_SW_MAJOR_VERSION_C            (1U)
#define PORT_SW_MINOR_VERSION_C            (0U)
#define PORT_SW_PATCH_VERSION_C            (0U)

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

/* ====================================================================================================================
 *                                            LOCAL DATA DEFINITIONS
 * ==================================================================================================================== */

#define PORT_START_SEC_VAR_CLEARED_UNSPECIFIED
#include "Port_MemMap.h"

/** @brief Holds the internal initialization state of the Port Driver */
static Port_ModuleStateType s_DriverState = PORT_STATE_UNINIT;

/** @brief Active configuration pointer set during Port_Init */
static const Port_ConfigType *s_ConfigPtr = NULL_PTR;

#define PORT_STOP_SEC_VAR_CLEARED_UNSPECIFIED
#include "Port_MemMap.h"

/* ====================================================================================================================
 *                                      LOCAL VALIDATION FUNCTION PROTOTYPES
 * ==================================================================================================================== */

#define PORT_START_SEC_CODE
#include "Port_MemMap.h"

static Std_ReturnType Port_ValidatePtrInit(uint8 para_CoreId_u8, const Port_ConfigType *para_Config_ptr);
static Std_ReturnType Port_ValidateInitialized(uint8 ServiceID);
static Std_ReturnType Port_ValidatePinId(Port_PinType PinID, uint8 ServiceID);

/* ====================================================================================================================
 *                                      LOCAL VALIDATION FUNCTION IMPLEMENTATION
 * ==================================================================================================================== */

/**
 * @brief       Validates configuration pointer passed to Port_Init.
 * @param[in]   para_CoreId_u8  Core identification.
 * @param[in]   para_Config_ptr Pointer to Port configuration.
 * @return      E_OK if validation passed, E_NOT_OK otherwise.
 */
static Std_ReturnType Port_ValidatePtrInit(uint8 para_CoreId_u8, const Port_ConfigType *para_Config_ptr)
{
    Std_ReturnType retVal = E_OK;
    (void)para_CoreId_u8;

#if (PORT_DEV_ERROR_DETECT == STD_ON)
    if (NULL_PTR == para_Config_ptr)
    {
        (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, PORT_SID_INIT, PORT_E_INIT_FAILED);
        retVal = E_NOT_OK;
    }
    else if (NULL_PTR == para_Config_ptr->PinConfigPtr)
    {
        (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, PORT_SID_INIT, PORT_E_INIT_FAILED);
        retVal = E_NOT_OK;
    }
    else
    {
        /* Structure pointer check passed */
    }
#else
    if ((NULL_PTR == para_Config_ptr) || (NULL_PTR == para_Config_ptr->PinConfigPtr))
    {
        retVal = E_NOT_OK;
    }
#endif

    return retVal;
}

/**
 * @brief       Validates whether the Port Driver is initialized.
 * @param[in]   ServiceID Service ID of caller API.
 * @return      E_OK if initialized, E_NOT_OK otherwise.
 */
static Std_ReturnType Port_ValidateInitialized(uint8 ServiceID)
{
    Std_ReturnType retVal = E_OK;

#if (PORT_DEV_ERROR_DETECT == STD_ON)
    if (PORT_STATE_INIT != s_DriverState)
    {
        (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, ServiceID, PORT_E_UNINIT);
        retVal = E_NOT_OK;
    }
#else
    if (PORT_STATE_INIT != s_DriverState)
    {
        retVal = E_NOT_OK;
    }
#endif

    return retVal;
}

/**
 * @brief       Validates whether Pin ID is within configured range.
 * @param[in]   PinID     Symbolic Pin ID.
 * @param[in]   ServiceID Service ID of caller API.
 * @return      E_OK if valid, E_NOT_OK otherwise.
 */
static Std_ReturnType Port_ValidatePinId(Port_PinType PinID, uint8 ServiceID)
{
    Std_ReturnType retVal = E_OK;

#if (PORT_DEV_ERROR_DETECT == STD_ON)
    if ((NULL_PTR == s_ConfigPtr) || (PinID >= s_ConfigPtr->NumberOfPins))
    {
        (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, ServiceID, PORT_E_PARAM_PIN);
        retVal = E_NOT_OK;
    }
#else
    if ((NULL_PTR == s_ConfigPtr) || (PinID >= s_ConfigPtr->NumberOfPins))
    {
        retVal = E_NOT_OK;
    }
#endif

    return retVal;
}

/* ====================================================================================================================
 *                                           GLOBAL API IMPLEMENTATION
 * ==================================================================================================================== */

/**
 * @brief       Initializes the Port Driver module.
 * @implements  SWS_Port_00140, SWS_Port_00001, SWS_Port_00002, SWS_Port_00055, SWS_Port_00087
 */
void Port_Init(const Port_ConfigType *ConfigPtr)
{
    /* Validate configuration pointer */
    if (E_OK == Port_ValidatePtrInit(0U, ConfigPtr))
    {
        /* Call IPC layer to translate and configure hardware registers */
        Port_Ipc_Init(ConfigPtr);

        /* Save configuration pointer and update internal state machine */
        s_ConfigPtr = ConfigPtr;
        s_DriverState = PORT_STATE_INIT;
    }
    else
    {
        /* DET reported in Port_ValidatePtrInit or initialization stopped */
    }
}

#if (PORT_SET_PIN_DIRECTION_API == STD_ON)
/**
 * @brief       Sets the port pin direction during runtime.
 * @implements  SWS_Port_00141, SWS_Port_00063, SWS_Port_00075, SWS_Port_00077, SWS_Port_00087, SWS_Port_00138
 */
void Port_SetPinDirection(Port_PinType Pin, Port_PinDirectionType Direction)
{
    /* [SWS_Port_00077] Step 1: Check driver initialization state */
    if (E_OK == Port_ValidateInitialized(PORT_SID_SET_PIN_DIRECTION))
    {
        /* [SWS_Port_00077] Step 2: Check Pin parameter validity */
        if (E_OK == Port_ValidatePinId(Pin, PORT_SID_SET_PIN_DIRECTION))
        {
            /* [SWS_Port_00077] Step 3: Check direction changeability */
            if ((boolean)FALSE == s_ConfigPtr->PinConfigPtr[Pin].DirectionChangeable)
            {
#if (PORT_DEV_ERROR_DETECT == STD_ON)
                (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, PORT_SID_SET_PIN_DIRECTION, PORT_E_DIRECTION_UNCHANGEABLE);
#endif
            }
            /* Step 4: Check direction value */
            else if ((PORT_PIN_IN != Direction) && (PORT_PIN_OUT != Direction))
            {
#if (PORT_DEV_ERROR_DETECT == STD_ON)
                (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, PORT_SID_SET_PIN_DIRECTION, PORT_E_PARAM_INVALID_DIRECTION);
#endif
            }
            else
            {
                /* [SWS_Port_00075] Atomicity protected by critical section */
                SchM_Enter_Port_PORT_EXCLUSIVE_AREA_00();

                Port_Ipc_SetPinDirection(Pin, Direction);

                SchM_Exit_Port_PORT_EXCLUSIVE_AREA_00();
            }
        }
    }
}
#endif /* (PORT_SET_PIN_DIRECTION_API == STD_ON) */

/**
 * @brief       Refreshes port direction for unchangeable pins.
 * @implements  SWS_Port_00142, SWS_Port_00060, SWS_Port_00061, SWS_Port_00075, SWS_Port_00087
 */
void Port_RefreshPortDirection(void)
{
    /* Step 1: Check driver initialization state */
    if (E_OK == Port_ValidateInitialized(PORT_SID_REFRESH_PORT_DIRECTION))
    {
        /* Atomicity protected by critical section */
        SchM_Enter_Port_PORT_EXCLUSIVE_AREA_00();

        Port_Ipc_RefreshPortDirection(s_ConfigPtr);

        SchM_Exit_Port_PORT_EXCLUSIVE_AREA_00();
    }
}

#if (PORT_VERSION_INFO_API == STD_ON)
/**
 * @brief       Returns the version information of this module.
 * @implements  SWS_Port_00143, SWS_Port_00225, SWS_Port_00087
 */
void Port_GetVersionInfo(Std_VersionInfoType *versioninfo)
{
#if (PORT_DEV_ERROR_DETECT == STD_ON)
    if (NULL_PTR == versioninfo)
    {
        (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, PORT_SID_GET_VERSION_INFO, PORT_E_PARAM_POINTER);
    }
    else
#endif
    {
        versioninfo->vendorID         = PORT_VENDOR_ID;
        versioninfo->moduleID         = PORT_MODULE_ID;
        versioninfo->sw_major_version = PORT_SW_MAJOR_VERSION;
        versioninfo->sw_minor_version = PORT_SW_MINOR_VERSION;
        versioninfo->sw_patch_version = PORT_SW_PATCH_VERSION;
    }
}
#endif /* (PORT_VERSION_INFO_API == STD_ON) */

#if (PORT_SET_PIN_MODE_API == STD_ON)
/**
 * @brief       Sets the port pin mode during runtime.
 * @implements  SWS_Port_00145, SWS_Port_00075, SWS_Port_00077, SWS_Port_00087, SWS_Port_00125, SWS_Port_00223
 */
void Port_SetPinMode(Port_PinType Pin, Port_PinModeType Mode)
{
    /* [SWS_Port_00077] Step 1: Check driver initialization state */
    if (E_OK == Port_ValidateInitialized(PORT_SID_SET_PIN_MODE))
    {
        /* [SWS_Port_00077] Step 2: Check Pin parameter validity */
        if (E_OK == Port_ValidatePinId(Pin, PORT_SID_SET_PIN_MODE))
        {
            /* [SWS_Port_00223] Step 3: Check mode changeability */
            if ((boolean)FALSE == s_ConfigPtr->PinConfigPtr[Pin].ModeChangeable)
            {
#if (PORT_DEV_ERROR_DETECT == STD_ON)
                (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, PORT_SID_SET_PIN_MODE, PORT_E_MODE_UNCHANGEABLE);
#endif
            }
            /* Step 4: Validate mode range */
            else if (Mode > 0x0FU)
            {
#if (PORT_DEV_ERROR_DETECT == STD_ON)
                (void)Det_ReportError(PORT_MODULE_ID, PORT_INSTANCE_ID, PORT_SID_SET_PIN_MODE, PORT_E_PARAM_INVALID_MODE);
#endif
            }
            else
            {
                /* [SWS_Port_00075] Atomicity protected by critical section */
                SchM_Enter_Port_PORT_EXCLUSIVE_AREA_00();

                Port_Ipc_SetPinMode(Pin, Mode);

                SchM_Exit_Port_PORT_EXCLUSIVE_AREA_00();
            }
        }
    }
}

/**
 * @brief       Resets the port pin mode back to its initial configured mode.
 */
void Port_ResetPinMode(Port_PinType Pin)
{
    /* Step 1: Check driver initialization state */
    if (E_OK == Port_ValidateInitialized(PORT_SID_RESET_PIN_MODE))
    {
        /* Step 2: Check Pin parameter validity */
        if (E_OK == Port_ValidatePinId(Pin, PORT_SID_RESET_PIN_MODE))
        {
            Port_PinModeType initialMode = s_ConfigPtr->PinConfigPtr[Pin].InitialMode;

            /* Atomicity protected by critical section */
            SchM_Enter_Port_PORT_EXCLUSIVE_AREA_00();

            Port_Ipc_SetPinMode(Pin, initialMode);

            SchM_Exit_Port_PORT_EXCLUSIVE_AREA_00();
        }
    }
}
#endif /* (PORT_SET_PIN_MODE_API == STD_ON) */

#define PORT_STOP_SEC_CODE
#include "Port_MemMap.h"
