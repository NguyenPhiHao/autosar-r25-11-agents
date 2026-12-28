/*==================================================================================================
*   Project              : AUTOSAR MCAL
*   Platform             : ARM Cortex-M4
*   Peripheral           : GPIO (STM32F407VG)
*   Dependencies         : Dio.h, Det.h
*
*   Autosar Version      : R25-11
*   Technical Ref        : AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)
*   Author               : HaoNP
*   Company              : H-Car Autosar Technology Inc.
==================================================================================================*/

/*==================================================================================================
*                                        INCLUDE FILES
==================================================================================================*/
#include "Dio.h"
#include "Dio_VersionInfo.h"

#if (DIO_DEV_ERROR_DETECT == STD_ON)
#include "Det.h"
#endif

/*==================================================================================================
*                                 SOURCE FILE VERSION CHECK
==================================================================================================*/
#define DIO_VENDOR_ID_C                      (15U)
#define DIO_MODULE_ID_C                      (120U)
#define DIO_AR_RELEASE_MAJOR_VERSION_C       (25U)
#define DIO_AR_RELEASE_MINOR_VERSION_C       (11U)
#define DIO_AR_RELEASE_REVISION_VERSION_C    (0U)
#define DIO_SW_MAJOR_VERSION_C               (1U)
#define DIO_SW_MINOR_VERSION_C               (0U)
#define DIO_SW_PATCH_VERSION_C               (0U)

#if (DIO_VENDOR_ID_C != DIO_VENDOR_ID)
    #error "Dio.c and Dio_VersionInfo.h have different vendor ids"
#endif

#if ((DIO_AR_RELEASE_MAJOR_VERSION_C != DIO_AR_RELEASE_MAJOR_VERSION) || \
     (DIO_AR_RELEASE_MINOR_VERSION_C != DIO_AR_RELEASE_MINOR_VERSION) || \
     (DIO_AR_RELEASE_REVISION_VERSION_C != DIO_AR_RELEASE_REVISION_VERSION))
    #error "AutoSar Version Numbers of Dio.c and Dio_VersionInfo.h are different"
#endif

/*==================================================================================================
*                                     LOCAL FUNCTIONS
==================================================================================================*/
#define DIO_START_SEC_CODE
#include "MemMap.h"

/**
* @brief        Helper function to validate port ID.
* @param[in]    para_PortID  Port ID to check.
* @return       Std_ReturnType E_OK if valid, E_NOT_OK otherwise.
*/
static Std_ReturnType Dio_PortCheck(Dio_PortType para_PortID)
{
    Std_ReturnType retVal = E_NOT_OK;

    if (para_PortID < DIO_NUM_PORTS)
    {
        retVal = E_OK;
    }

    return retVal;
}

/*==================================================================================================
*                                    GLOBAL FUNCTIONS
==================================================================================================*/

/* @implements SWS_Dio_00133, SWS_Dio_00027, SWS_Dio_00051 */
Dio_LevelType Dio_ReadChannel(Dio_ChannelType ChannelId)
{
    Dio_LevelType retLevel = (Dio_LevelType)STD_LOW;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_NUM_CHANNELS)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_READCHANNEL, (uint8)DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else
#endif
    {
        retLevel = Dio_Ipc_ReadChannel((Dio_Ipc_ChannelType)ChannelId);
    }

    return retLevel;
}

/* @implements SWS_Dio_00134, SWS_Dio_00028, SWS_Dio_00051 */
void Dio_WriteChannel(Dio_ChannelType ChannelId, Dio_LevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_NUM_CHANNELS)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_WRITECHANNEL, (uint8)DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else if ((Level != (Dio_LevelType)STD_LOW) && (Level != (Dio_LevelType)STD_HIGH))
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_WRITECHANNEL, (uint8)DIO_E_PARAM_LEVEL);
    }
    else
#endif
    {
        Dio_Ipc_WriteChannel((Dio_Ipc_ChannelType)ChannelId, (Dio_Ipc_LevelType)Level);
    }
}

/* @implements SWS_Dio_00135, SWS_Dio_00031 */
Dio_PortLevelType Dio_ReadPort(Dio_PortType PortId)
{
    Dio_PortLevelType retPortLevel = (Dio_PortLevelType)0U;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (Dio_PortCheck(PortId) != E_OK)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_READPORT, (uint8)DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        retPortLevel = Dio_Ipc_ReadPort((Dio_Ipc_PortType)PortId);
    }

    return retPortLevel;
}

/* @implements SWS_Dio_00136, SWS_Dio_00034 */
void Dio_WritePort(Dio_PortType PortId, Dio_PortLevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (Dio_PortCheck(PortId) != E_OK)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_WRITEPORT, (uint8)DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        Dio_Ipc_WritePort((Dio_Ipc_PortType)PortId, (Dio_Ipc_PortLevelType)Level);
    }
}

/* @implements SWS_Dio_00137, SWS_Dio_00037 */
Dio_PortLevelType Dio_ReadChannelGroup(const Dio_ChannelGroupType * ChannelGroupIdPtr)
{
    Dio_PortLevelType retGroupLevel = (Dio_PortLevelType)0U;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelGroupIdPtr == NULL_PTR)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_READCHANNELGROUP, (uint8)DIO_E_PARAM_POINTER);
    }
    else if (Dio_PortCheck(ChannelGroupIdPtr->port) != E_OK)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_READCHANNELGROUP, (uint8)DIO_E_PARAM_INVALID_GROUP_ID);
    }
    else
#endif
    {
        Dio_Ipc_ChannelGroupType ipcGroup;
        ipcGroup.mask   = ChannelGroupIdPtr->mask;
        ipcGroup.offset = ChannelGroupIdPtr->offset;
        ipcGroup.port   = ChannelGroupIdPtr->port;

        retGroupLevel = Dio_Ipc_ReadChannelGroup(&ipcGroup);
    }

    return retGroupLevel;
}

/* @implements SWS_Dio_00138, SWS_Dio_00040 */
void Dio_WriteChannelGroup(const Dio_ChannelGroupType * ChannelGroupIdPtr, Dio_PortLevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelGroupIdPtr == NULL_PTR)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_WRITECHANNELGROUP, (uint8)DIO_E_PARAM_POINTER);
    }
    else if (Dio_PortCheck(ChannelGroupIdPtr->port) != E_OK)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_WRITECHANNELGROUP, (uint8)DIO_E_PARAM_INVALID_GROUP_ID);
    }
    else
#endif
    {
        Dio_Ipc_ChannelGroupType ipcGroup;
        ipcGroup.mask   = ChannelGroupIdPtr->mask;
        ipcGroup.offset = ChannelGroupIdPtr->offset;
        ipcGroup.port   = ChannelGroupIdPtr->port;

        Dio_Ipc_WriteChannelGroup(&ipcGroup, (Dio_Ipc_PortLevelType)Level);
    }
}

/* @implements SWS_Dio_00139, SWS_Dio_00114 */
void Dio_GetVersionInfo(Std_VersionInfoType * versioninfo)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (versioninfo == NULL_PTR)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_GETVERSIONINFO, (uint8)DIO_E_PARAM_POINTER);
    }
    else
#endif
    {
        versioninfo->vendorID         = (uint16)DIO_VENDOR_ID;
        versioninfo->moduleID         = (uint16)DIO_MODULE_ID;
        versioninfo->sw_major_version = (uint8)DIO_SW_MAJOR_VERSION;
        versioninfo->sw_minor_version = (uint8)DIO_SW_MINOR_VERSION;
        versioninfo->sw_patch_version = (uint8)DIO_SW_PATCH_VERSION;
    }
}

/* @implements SWS_Dio_00190, SWS_Dio_00191 */
Dio_LevelType Dio_FlipChannel(Dio_ChannelType ChannelId)
{
    Dio_LevelType retLevel = (Dio_LevelType)STD_LOW;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_NUM_CHANNELS)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_FLIPCHANNEL, (uint8)DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else
#endif
    {
        retLevel = Dio_Ipc_FlipChannel((Dio_Ipc_ChannelType)ChannelId);
    }

    return retLevel;
}

/* @implements SWS_Dio_00192, SWS_Dio_00193 */
void Dio_MaskedWritePort(Dio_PortType PortId, Dio_PortLevelType Level, Dio_PortLevelType Mask)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (Dio_PortCheck(PortId) != E_OK)
    {
        (void)Det_ReportError((uint16)DIO_MODULE_ID, (uint8)DIO_INSTANCE, (uint8)DIO_SID_MASKEDWRITEPORT, (uint8)DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        Dio_Ipc_MaskedWritePort((Dio_Ipc_PortType)PortId, (Dio_Ipc_PortLevelType)Level, (Dio_Ipc_PortLevelType)Mask);
    }
}

#define DIO_STOP_SEC_CODE
#include "MemMap.h"
