/* ========================================================================== */
/* Project Name: AUTOSAR MCAL                                                 */
/* Microcontrollers: STM32F407VG                                              */
/* Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)                       */
/* Author: HaoNP                                                              */
/* Company: H-Car Autosar Technology Inc.                                     */
/* ========================================================================== */

/**
 * @file Dio.c
 * @brief Implementation of High-Level Driver (HLD-MCAL) for AUTOSAR R25-11 DIO Module.
 */

/* ========================================================================== */
/*                                 INCLUDES                                   */
/* ========================================================================== */
#include "Dio.h"
#include "Dio_VersionInfo.h"

#if (DIO_DEV_ERROR_DETECT == STD_ON)
#include "Det.h"
#endif

/* ========================================================================== */
/*                         VERSION CHECKING MACROS                            */
/* ========================================================================== */
#define DIO_VENDOR_ID_C                   (15U)
#define DIO_MODULE_ID_C                   (120U)
#define DIO_AR_RELEASE_MAJOR_VERSION_C    (25U)
#define DIO_AR_RELEASE_MINOR_VERSION_C    (11U)
#define DIO_AR_RELEASE_REVISION_VERSION_C (0U)
#define DIO_SW_MAJOR_VERSION_C            (1U)
#define DIO_SW_MINOR_VERSION_C            (0U)
#define DIO_SW_PATCH_VERSION_C            (0U)

/* Check version compatibility with Header */
#if (DIO_VENDOR_ID != DIO_VENDOR_ID_C)
    #error "Dio.c and Dio_VersionInfo.h Vendor ID mismatch"
#endif
#if (DIO_MODULE_ID != DIO_MODULE_ID_C)
    #error "Dio.c and Dio_VersionInfo.h Module ID mismatch"
#endif
#if (DIO_AR_RELEASE_MAJOR_VERSION != DIO_AR_RELEASE_MAJOR_VERSION_C) || \
    (DIO_AR_RELEASE_MINOR_VERSION != DIO_AR_RELEASE_MINOR_VERSION_C) || \
    (DIO_AR_RELEASE_REVISION_VERSION != DIO_AR_RELEASE_REVISION_VERSION_C)
    #error "Dio.c and Dio_VersionInfo.h AUTOSAR Release Version mismatch"
#endif
#if (DIO_SW_MAJOR_VERSION != DIO_SW_MAJOR_VERSION_C) || \
    (DIO_SW_MINOR_VERSION != DIO_SW_MINOR_VERSION_C) || \
    (DIO_SW_PATCH_VERSION != DIO_SW_PATCH_VERSION_C)
    #error "Dio.c and Dio_VersionInfo.h Software Version mismatch"
#endif

/* ========================================================================== */
/*                              LOCAL HELPER MACROS                           */
/* ========================================================================== */
#define DIO_NUM_CHANNELS_PER_PORT         (16U)
#define DIO_MAX_VALID_CHANNEL_ID          (DIO_NUM_CHANNELS_PER_PORT * DIO_MAX_PORTS)

/* ========================================================================== */
/*                           FUNCTION DEFINITIONS                             */
/* ========================================================================== */

#define DIO_START_SEC_CODE
#include "Dio_MemMap.h"

/* @implements SWS_Dio_00133 */
Dio_LevelType Dio_ReadChannel(Dio_ChannelType ChannelId)
{
    Dio_LevelType retLevel = STD_LOW;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_MAX_VALID_CHANNEL_ID)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_READCHANNEL, DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else
#endif
    {
        retLevel = Dio_Ipc_ReadChannel(ChannelId);
    }

    return retLevel;
}

/* @implements SWS_Dio_00134 */
void Dio_WriteChannel(Dio_ChannelType ChannelId, Dio_LevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_MAX_VALID_CHANNEL_ID)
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

/* @implements SWS_Dio_00135 */
Dio_PortLevelType Dio_ReadPort(Dio_PortType PortId)
{
    Dio_PortLevelType retPortValue = 0U;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (PortId >= DIO_MAX_PORTS)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_READPORT, DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        retPortValue = Dio_Ipc_ReadPort(PortId);
    }

    return retPortValue;
}

/* @implements SWS_Dio_00136 */
void Dio_WritePort(Dio_PortType PortId, Dio_PortLevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (PortId >= DIO_MAX_PORTS)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITEPORT, DIO_E_PARAM_INVALID_PORT_ID);
    }
    else
#endif
    {
        Dio_Ipc_WritePort(PortId, Level);
    }
}

/* @implements SWS_Dio_00137 */
Dio_PortLevelType Dio_ReadChannelGroup(const Dio_ChannelGroupType *ChannelGroupIdPtr)
{
    Dio_PortLevelType groupLevel = 0U;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelGroupIdPtr == NULL_PTR)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_READCHANNELGROUP, DIO_E_PARAM_POINTER);
    }
    else if (ChannelGroupIdPtr->port >= DIO_MAX_PORTS)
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

/* @implements SWS_Dio_00138 */
void Dio_WriteChannelGroup(const Dio_ChannelGroupType *ChannelGroupIdPtr, Dio_PortLevelType Level)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelGroupIdPtr == NULL_PTR)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITECHANNELGROUP, DIO_E_PARAM_POINTER);
    }
    else if (ChannelGroupIdPtr->port >= DIO_MAX_PORTS)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_WRITECHANNELGROUP, DIO_E_PARAM_INVALID_GROUP_ID);
    }
    else
#endif
    {
        Dio_Ipc_WriteChannelGroup(ChannelGroupIdPtr, Level);
    }
}

/* @implements SWS_Dio_00139 */
void Dio_GetVersionInfo(Std_VersionInfoType *versioninfo)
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

/* @implements SWS_Dio_00190 */
Dio_LevelType Dio_FlipChannel(Dio_ChannelType ChannelId)
{
    Dio_LevelType flippedLevel = STD_LOW;

#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (ChannelId >= DIO_MAX_VALID_CHANNEL_ID)
    {
        (void)Det_ReportError(DIO_MODULE_ID, DIO_INSTANCE, DIO_SID_FLIPCHANNEL, DIO_E_PARAM_INVALID_CHANNEL_ID);
    }
    else
#endif
    {
        flippedLevel = Dio_Ipc_FlipChannel(ChannelId);
    }

    return flippedLevel;
}

/* @implements SWS_Dio_00300 */
void Dio_MaskedWritePort(Dio_PortType PortId, Dio_PortLevelType Level, Dio_PortLevelType Mask)
{
#if (DIO_DEV_ERROR_DETECT == STD_ON)
    if (PortId >= DIO_MAX_PORTS)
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
#include "Dio_MemMap.h"
