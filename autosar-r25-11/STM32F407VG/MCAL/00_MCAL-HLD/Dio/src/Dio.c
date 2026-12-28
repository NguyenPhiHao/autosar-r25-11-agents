/**
 * @file        Dio.c
 * @brief       AUTOSAR R25-11 DIO Driver High-Level Source File
 * @details     Implements DET validation checks, AUTOSAR SWS constraints,
 *              and delegates hardware operation to the IPC MCAL layer.
 *
 * @project     AUTOSAR MCAL
 * @target      STM32F407VG
 * @platform    ARM Cortex-M4F
 * @autosar     AUTOSAR Classic Platform Release R25-11
 * @author      HaoNP
 * @company     H-Car Autosar Technology Inc.
 */

/* ========================================================================== */
/*                                INCLUDES                                    */
/* ========================================================================== */
#include "Dio.h"

#if (DIO_DEV_ERROR_DETECT == STD_ON)
#include "Det.h"
#endif

/* ========================================================================== */
/*                           VERSION CHECKING                                 */
/* ========================================================================== */
#if (DIO_AR_RELEASE_MAJOR_VERSION != 25U)
    #error "Dio.c : AUTOSAR Major Version mismatch (Expected 25)"
#endif
#if (DIO_AR_RELEASE_MINOR_VERSION != 11U)
    #error "Dio.c : AUTOSAR Minor Version mismatch (Expected 11)"
#endif
#if (DIO_AR_RELEASE_REVISION_VERSION != 0U)
    #error "Dio.c : AUTOSAR Revision Version mismatch (Expected 0)"
#endif

/* ========================================================================== */
/*                            LOCAL FUNCTIONS                                 */
/* ========================================================================== */

#define DIO_START_SEC_CODE
#include "MemMap.h"

/**
 * @brief       Helper function to validate Port ID parameter.
 * @param[in]   para_PortID  Port identifier to check.
 * @return      Std_ReturnType  E_OK if valid, E_NOT_OK if invalid.
 */
Std_ReturnType Dio_PortCheck(Dio_PortType para_PortID)
{
    Std_ReturnType retVal = E_NOT_OK;

    if (para_PortID < DIO_NUM_PORTS)
    {
        retVal = E_OK;
    }

    return retVal;
}

/* ========================================================================== */
/*                            GLOBAL FUNCTIONS                                */
/* ========================================================================== */

/**
 * @brief       Returns the value of the specified DIO channel.
 * @implements  SWS_Dio_00133, SWS_Dio_00027, SWS_Dio_00089, SWS_Dio_00118
 */
Dio_LevelType Dio_ReadChannel(Dio_ChannelType ChannelId)
{
    Dio_LevelType channelLevel = STD_LOW;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_NUM_CHANNELS)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_READCHANNEL, DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else
#endif
    {
        channelLevel = Dio_Ipc_ReadChannel(ChannelId);
    }

    return channelLevel;
}

/**
 * @brief       Sets the level of a DIO channel.
 * @implements  SWS_Dio_00134, SWS_Dio_00028, SWS_Dio_00089, SWS_Dio_00119
 */
void Dio_WriteChannel(Dio_ChannelType ChannelId, Dio_LevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_NUM_CHANNELS)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITECHANNEL, DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else if ((Level != STD_LOW) && (Level != STD_HIGH))
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITECHANNEL, DIO_E_PARAM_LEVEL);
    }
    else
#endif
    {
        Dio_Ipc_WriteChannel(ChannelId, Level);
    }
}

/**
 * @brief       Returns the level of all channels of configured port.
 * @implements  SWS_Dio_00135, SWS_Dio_00031, SWS_Dio_00089, SWS_Dio_00118
 */
Dio_PortLevelType Dio_ReadPort(Dio_PortType PortId)
{
    Dio_PortLevelType portLevel = (Dio_PortLevelType)0U;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (Dio_PortCheck(PortId) != E_OK)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_READPORT, DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        portLevel = Dio_Ipc_ReadPort(PortId);
    }

    return portLevel;
}

/**
 * @brief       Sets the level of a configured port.
 * @implements  SWS_Dio_00136, SWS_Dio_00034, SWS_Dio_00089, SWS_Dio_00119
 */
void Dio_WritePort(Dio_PortType PortId, Dio_PortLevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (Dio_PortCheck(PortId) != E_OK)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITEPORT, DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        Dio_Ipc_WritePort(PortId, Level);
    }
}

/**
 * @brief       Reads a subset of the adjoining pins of a port (channel group).
 * @implements  SWS_Dio_00137, SWS_Dio_00037, SWS_Dio_00089, SWS_Dio_00118
 */
Dio_PortLevelType Dio_ReadChannelGroup(const Dio_ChannelGroupType * ChannelGroupIdPtr)
{
    Dio_PortLevelType groupLevel = (Dio_PortLevelType)0U;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelGroupIdPtr == NULL_PTR)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_READCHANNELGROUP, DIO_E_PARAM_POINTER);
    }
    else if (Dio_PortCheck(ChannelGroupIdPtr->port) != E_OK)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_READCHANNELGROUP, DIO_E_PARAM_INVALID_GROUP_ID);
    }
    else
#endif
    {
        groupLevel = Dio_Ipc_ReadChannelGroup(ChannelGroupIdPtr);
    }

    return groupLevel;
}

/**
 * @brief       Sets a subset of the adjoining pins of a port (channel group).
 * @implements  SWS_Dio_00138, SWS_Dio_00040, SWS_Dio_00089, SWS_Dio_00119
 */
void Dio_WriteChannelGroup(const Dio_ChannelGroupType * ChannelGroupIdPtr, Dio_PortLevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelGroupIdPtr == NULL_PTR)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITECHANNELGROUP, DIO_E_PARAM_POINTER);
    }
    else if (Dio_PortCheck(ChannelGroupIdPtr->port) != E_OK)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITECHANNELGROUP, DIO_E_PARAM_INVALID_GROUP_ID);
    }
    else
#endif
    {
        Dio_Ipc_WriteChannelGroup(ChannelGroupIdPtr, Level);
    }
}

/**
 * @brief       Service to get the version information of this module.
 * @implements  SWS_Dio_00139, SWS_Dio_00114
 */
void Dio_GetVersionInfo(Std_VersionInfoType * versioninfo)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (versioninfo == NULL_PTR)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_GETVERSIONINFO, DIO_E_PARAM_POINTER);
    }
    else
#endif
    {
        versioninfo->vendorID         = DIO_VENDOR_ID;
        versioninfo->moduleID         = DIO_MODULE_ID;
        versioninfo->sw_major_version = DIO_SW_MAJOR_VERSION;
        versioninfo->sw_minor_version = DIO_SW_MINOR_VERSION;
        versioninfo->sw_patch_version = DIO_SW_PATCH_VERSION;
    }
}

/**
 * @brief       Service to flip (invert) the level of a channel and return the new level.
 * @implements  SWS_Dio_00190, SWS_Dio_00191
 */
Dio_LevelType Dio_FlipChannel(Dio_ChannelType ChannelId)
{
    Dio_LevelType channelLevel = STD_LOW;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_NUM_CHANNELS)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_FLIPCHANNEL, DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else
#endif
    {
        channelLevel = Dio_Ipc_FlipChannel(ChannelId);
    }

    return channelLevel;
}

/**
 * @brief       Service to set the level of a port using a mask.
 * @implements  SWS_Dio_00192, SWS_Dio_00193
 */
void Dio_MaskedWritePort(Dio_PortType PortId, Dio_PortLevelType Level, Dio_PortLevelType Mask)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (Dio_PortCheck(PortId) != E_OK)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_MASKEDWRITEPORT, DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        Dio_Ipc_MaskedWritePort(PortId, Level, Mask);
    }
}

#define DIO_STOP_SEC_CODE
#include "MemMap.h"
