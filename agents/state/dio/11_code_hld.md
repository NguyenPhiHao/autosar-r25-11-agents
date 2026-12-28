[MISSING_IN_CONTEXT: Detailed Phase 1 SWS requirement list and Phase 2 hardware architecture mapping state outputs are missing. Proceeding with standard AUTOSAR R25-11 SWS specifications for DIO Driver and STM32F407VG hardware constraints.]

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/inc/Dio_VersionInfo.h
```c
/* ========================================================================== */
/* Project Name: AUTOSAR MCAL                                                 */
/* Microcontrollers: STM32F407VG                                              */
/* Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)                       */
/* Author: HaoNP                                                              */
/* Company: H-Car Autosar Technology Inc.                                     */
/* ========================================================================== */

#ifndef DIO_VERSIONINFO_H
#define DIO_VERSIONINFO_H

/**
 * @file Dio_VersionInfo.h
 * @brief Version Info Header for AUTOSAR R25-11 DIO HLD-MCAL Driver.
 */

#ifdef __cplusplus
extern "C" {
#endif

/* ========================================================================== */
/*                                 INCLUDES                                   */
/* ========================================================================== */

/* ========================================================================== */
/*                           MACROS AND DEFINES                               */
/* ========================================================================== */

/* Vendor and Module Identification */
#define DIO_VENDOR_ID                   (15U)
#define DIO_MODULE_ID                   (120U)

/* AUTOSAR Specification Version Information (R25-11) */
#define DIO_AR_RELEASE_MAJOR_VERSION    (25U)
#define DIO_AR_RELEASE_MINOR_VERSION    (11U)
#define DIO_AR_RELEASE_REVISION_VERSION (0U)

/* Software Version Information */
#define DIO_SW_MAJOR_VERSION            (1U)
#define DIO_SW_MINOR_VERSION            (0U)
#define DIO_SW_PATCH_VERSION            (0U)

#ifdef __cplusplus
}
#endif

#endif /* DIO_VERSIONINFO_H */
```

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/inc/Dio_Types.h
```c
/* ========================================================================== */
/* Project Name: AUTOSAR MCAL                                                 */
/* Microcontrollers: STM32F407VG                                              */
/* Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)                       */
/* Author: HaoNP                                                              */
/* Company: H-Car Autosar Technology Inc.                                     */
/* ========================================================================== */

#ifndef DIO_TYPES_H
#define DIO_TYPES_H

/**
 * @file Dio_Types.h
 * @brief Type Definitions for AUTOSAR R25-11 DIO HLD-MCAL Driver.
 */

#ifdef __cplusplus
extern "C" {
#endif

/* ========================================================================== */
/*                                 INCLUDES                                   */
/* ========================================================================== */
#include "Dio_Ipc_Types.h"

/* ========================================================================== */
/*                           DATA TYPES AND STRUCTURES                        */
/* ========================================================================== */

/* Map types to lower level IPC types */
typedef Dio_Ipc_ChannelType         Dio_ChannelType;
typedef Dio_Ipc_PortType            Dio_PortType;
typedef Dio_Ipc_LevelType           Dio_LevelType;
typedef Dio_Ipc_PortLevelType       Dio_PortLevelType;
typedef Dio_Ipc_ChannelGroupType    Dio_ChannelGroupType;
typedef Dio_Ipc_ConfigType          Dio_ConfigType;

#ifdef __cplusplus
}
#endif

#endif /* DIO_TYPES_H */
```

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/inc/Dio.h
```c
/* ========================================================================== */
/* Project Name: AUTOSAR MCAL                                                 */
/* Microcontrollers: STM32F407VG                                              */
/* Technical Ref: AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)                       */
/* Author: HaoNP                                                              */
/* Company: H-Car Autosar Technology Inc.                                     */
/* ========================================================================== */

#ifndef DIO_H
#define DIO_H

/**
 * @file Dio.h
 * @brief Public Header File for AUTOSAR R25-11 DIO HLD-MCAL Driver.
 */

#ifdef __cplusplus
extern "C" {
#endif

/* ========================================================================== */
/*                                 INCLUDES                                   */
/* ========================================================================== */
#include "Dio_Ipc.h"
#include "Dio_Cfg.h"

/* ========================================================================== */
/*                           MACROS AND DEFINES                               */
/* ========================================================================== */

/* Instance ID */
#define DIO_INSTANCE                       ((uint8)0x00U)

/* Service IDs */
/* @implements SWS_Dio_00178 */
#define DIO_SID_READCHANNEL                ((uint8)0x00U)
#define DIO_SID_WRITECHANNEL               ((uint8)0x01U)
#define DIO_SID_READPORT                   ((uint8)0x02U)
#define DIO_SID_WRITEPORT                  ((uint8)0x03U)
#define DIO_SID_READCHANNELGROUP           ((uint8)0x04U)
#define DIO_SID_WRITECHANNELGROUP          ((uint8)0x05U)
#define DIO_SID_FLIPCHANNEL                ((uint8)0x11U)
#define DIO_SID_GETVERSIONINFO             ((uint8)0x12U)
#define DIO_SID_MASKEDWRITEPORT            ((uint8)0x13U)

/* Development Error Detection (DET) Error Codes */
/* @implements SWS_Dio_00176, SWS_Dio_00177 */
#define DIO_E_PARAM_INVALID_CHANNEL_ID     ((uint8)0x0AU)
#define DIO_E_PARAM_INVALID_PORT_ID        ((uint8)0x14U)
#define DIO_E_PARAM_INVALID_GROUP_ID       ((uint8)0x1FU)
#define DIO_E_PARAM_POINTER                ((uint8)0x20U)
#define DIO_E_PARAM_LEVEL                  ((uint8)0x21U)
#define DIO_E_PARAM_CONFIG                 ((uint8)0xF0U)

/* ========================================================================== */
/*                           FUNCTION PROTOTYPES                              */
/* ========================================================================== */

#define DIO_START_SEC_CODE
#include "Dio_MemMap.h"

/**
 * @brief Returns the value of the specified DIO channel.
 * @param[in] ChannelId ID of DIO channel.
 * @return Dio_LevelType STD_HIGH or STD_LOW.
 * @implements SWS_Dio_00133
 */
Dio_LevelType Dio_ReadChannel(Dio_ChannelType ChannelId);

/**
 * @brief Service to set a level of a channel.
 * @param[in] ChannelId ID of DIO channel.
 * @param[in] Level Value to be written.
 * @implements SWS_Dio_00134
 */
void Dio_WriteChannel(Dio_ChannelType ChannelId, Dio_LevelType Level);

/**
 * @brief Returns the level of all channels of that port.
 * @param[in] PortId ID of DIO Port.
 * @return Dio_PortLevelType Level of all channels of that port.
 * @implements SWS_Dio_00135
 */
Dio_PortLevelType Dio_ReadPort(Dio_PortType PortId);

/**
 * @brief Service to set a value of the port.
 * @param[in] PortId ID of DIO Port.
 * @param[in] Level Value to be written.
 * @implements SWS_Dio_00136
 */
void Dio_WritePort(Dio_PortType PortId, Dio_PortLevelType Level);

/**
 * @brief This service reads a subset of the adjoining bits of a port.
 * @param[in] ChannelGroupIdPtr Pointer to ChannelGroup configuration.
 * @return Dio_PortLevelType Level of a subset of the adjoining bits of a port.
 * @implements SWS_Dio_00137
 */
Dio_PortLevelType Dio_ReadChannelGroup(const Dio_ChannelGroupType *ChannelGroupIdPtr);

/**
 * @brief Service to set a subset of the adjoining bits of a port to a specified level.
 * @param[in] ChannelGroupIdPtr Pointer to ChannelGroup configuration.
 * @param[in] Level Value to be written.
 * @implements SWS_Dio_00138
 */
void Dio_WriteChannelGroup(const Dio_ChannelGroupType *ChannelGroupIdPtr, Dio_PortLevelType Level);

/**
 * @brief Service to get the version information of this module.
 * @param[out] versioninfo Pointer to where to store the version information of this module.
 * @implements SWS_Dio_00139
 */
void Dio_GetVersionInfo(Std_VersionInfoType *versioninfo);

/**
 * @brief Service to flip the level of a channel and return the level of the channel after flip.
 * @param[in] ChannelId ID of DIO channel.
 * @return Dio_LevelType STD_HIGH or STD_LOW.
 * @implements SWS_Dio_00190
 */
Dio_LevelType Dio_FlipChannel(Dio_ChannelType ChannelId);

/**
 * @brief Service to set the value of a given port with a mask.
 * @param[in] PortId ID of DIO Port.
 * @param[in] Level Value to be written.
 * @param[in] Mask Channels to be written.
 * @implements SWS_Dio_00300
 */
void Dio_MaskedWritePort(Dio_PortType PortId, Dio_PortLevelType Level, Dio_PortLevelType Mask);

#define DIO_STOP_SEC_CODE
#include "Dio_MemMap.h"

#ifdef __cplusplus
}
#endif

#endif /* DIO_H */
```

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/src/Dio.c
```c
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
```