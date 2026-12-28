### FILE: STM32F407VG/MCAL/00_MCAL-HLD/Dio/include/Dio_VersionInfo.h
```c
/**
 * @file        Dio_VersionInfo.h
 * @brief       AUTOSAR R25-11 DIO Driver Version Information Header
 * @details     Provides module identification and software/AUTOSAR version macros
 *              for the High-Level Driver (HLD) of the DIO module.
 *
 * @project     AUTOSAR MCAL
 * @target      STM32F407VG
 * @platform    ARM Cortex-M4F
 * @autosar     AUTOSAR Classic Platform Release R25-11
 * @author      HaoNP
 * @company     H-Car Autosar Technology Inc.
 */

#ifndef DIO_VERSIONINFO_H
#define DIO_VERSIONINFO_H

#ifdef __cplusplus
extern "C" {
#endif

/* ========================================================================== */
/*                                INCLUDES                                    */
/* ========================================================================== */

/* ========================================================================== */
/*                                 MACROS                                     */
/* ========================================================================== */

/**
 * @brief AUTOSAR Module Identifier for DIO Driver
 * @implements SWS_Dio_00157
 */
#define DIO_MODULE_ID                   (120U)

/**
 * @brief Vendor Identifier (H-Car Autosar Technology Inc.)
 */
#define DIO_VENDOR_ID                   (15U)

/**
 * @brief AUTOSAR Specification Release Major Version (R25-11 -> 25)
 */
#define DIO_AR_RELEASE_MAJOR_VERSION    (25U)

/**
 * @brief AUTOSAR Specification Release Minor Version (R25-11 -> 11)
 */
#define DIO_AR_RELEASE_MINOR_VERSION    (11U)

/**
 * @brief AUTOSAR Specification Release Revision Version (R25-11 -> 0)
 */
#define DIO_AR_RELEASE_REVISION_VERSION (0U)

/**
 * @brief Software Driver Major Version
 */
#define DIO_SW_MAJOR_VERSION            (1U)

/**
 * @brief Software Driver Minor Version
 */
#define DIO_SW_MINOR_VERSION            (0U)

/**
 * @brief Software Driver Patch Version
 */
#define DIO_SW_PATCH_VERSION            (0U)

#ifdef __cplusplus
}
#endif

#endif /* DIO_VERSIONINFO_H */
```

---

### FILE: STM32F407VG/MCAL/00_MCAL-HLD/Dio/include/Dio_Types.h
```c
/**
 * @file        Dio_Types.h
 * @brief       AUTOSAR R25-11 DIO Driver Type Definitions
 * @details     Defines channel, port, group, and level types for the DIO High-Level Driver.
 *
 * @project     AUTOSAR MCAL
 * @target      STM32F407VG
 * @platform    ARM Cortex-M4F
 * @autosar     AUTOSAR Classic Platform Release R25-11
 * @author      HaoNP
 * @company     H-Car Autosar Technology Inc.
 */

#ifndef DIO_TYPES_H
#define DIO_TYPES_H

#ifdef __cplusplus
extern "C" {
#endif

/* ========================================================================== */
/*                                INCLUDES                                    */
/* ========================================================================== */
#include "Dio_Ipc_Types.h"

/* ========================================================================== */
/*                              DATATYPES                                     */
/* ========================================================================== */

/**
 * @brief Type for numeric ID of a DIO channel.
 * @implements SWS_Dio_00182
 */
typedef Dio_Ipc_ChannelType Dio_ChannelType;

/**
 * @brief Type for numeric ID of a DIO port.
 * @implements SWS_Dio_00183
 */
typedef Dio_Ipc_PortType Dio_PortType;

/**
 * @brief Type for physical level of a DIO channel (STD_LOW or STD_HIGH).
 * @implements SWS_Dio_00184
 */
typedef Dio_Ipc_LevelType Dio_LevelType;

/**
 * @brief Type for representation of a DIO port level (bitmask of pin levels).
 * @implements SWS_Dio_00185
 */
typedef Dio_Ipc_PortLevelType Dio_PortLevelType;

/**
 * @brief Type for configuration of a DIO channel group.
 * @implements SWS_Dio_00186
 */
typedef Dio_Ipc_ChannelGroupType Dio_ChannelGroupType;

/**
 * @brief Type for DIO post-build configuration structure.
 * @implements SWS_Dio_00187
 */
typedef struct
{
    const Dio_ChannelGroupType * ChannelGroups; /**< Pointer to channel groups array */
    uint8                        NumGroups;     /**< Number of channel groups configured */
} Dio_ConfigType;

#ifdef __cplusplus
}
#endif

#endif /* DIO_TYPES_H */
```

---

### FILE: STM32F407VG/MCAL/00_MCAL-HLD/Dio/include/Dio.h
```c
/**
 * @file        Dio.h
 * @brief       AUTOSAR R25-11 DIO Driver High-Level Header File
 * @details     Provides Public API declarations, Development Error (DET) Service IDs,
 *              and Error Codes for the DIO module.
 *
 * @project     AUTOSAR MCAL
 * @target      STM32F407VG
 * @platform    ARM Cortex-M4F
 * @autosar     AUTOSAR Classic Platform Release R25-11
 * @author      HaoNP
 * @company     H-Car Autosar Technology Inc.
 */

#ifndef DIO_H
#define DIO_H

#ifdef __cplusplus
extern "C" {
#endif

/* ========================================================================== */
/*                                INCLUDES                                    */
/* ========================================================================== */
#include "Dio_Cfg.h"
#include "Dio_Types.h"
#include "Dio_VersionInfo.h"
#include "Dio_Ipc.h"

/* ========================================================================== */
/*                                 MACROS                                     */
/* ========================================================================== */

/** @brief Module Instance ID */
#define DIO_INSTANCE                       ((uint8)0x00U)

/* API Service IDs (SIDs) according to AUTOSAR SWS DIO */
/** @brief Service ID for Dio_ReadChannel */
#define DIO_SID_READCHANNEL                ((uint8)0x00U)
/** @brief Service ID for Dio_WriteChannel */
#define DIO_SID_WRITECHANNEL               ((uint8)0x01U)
/** @brief Service ID for Dio_ReadPort */
#define DIO_SID_READPORT                   ((uint8)0x02U)
/** @brief Service ID for Dio_WritePort */
#define DIO_SID_WRITEPORT                  ((uint8)0x03U)
/** @brief Service ID for Dio_ReadChannelGroup */
#define DIO_SID_READCHANNELGROUP           ((uint8)0x04U)
/** @brief Service ID for Dio_WriteChannelGroup */
#define DIO_SID_WRITECHANNELGROUP          ((uint8)0x05U)
/** @brief Service ID for Dio_FlipChannel */
#define DIO_SID_FLIPCHANNEL                ((uint8)0x11U)
/** @brief Service ID for Dio_GetVersionInfo */
#define DIO_SID_GETVERSIONINFO             ((uint8)0x12U)
/** @brief Service ID for Dio_MaskedWritePort */
#define DIO_SID_MASKEDWRITEPORT            ((uint8)0x13U)

/* Development Error Detection (DET) Error Codes */
/** @brief Invalid channel name requested */
#define DIO_E_PARAM_INVALID_CHANNEL_ID     ((uint8)0x0AU)
/** @brief Invalid port name requested */
#define DIO_E_PARAM_INVALID_PORT_ID        ((uint8)0x14U)
/** @brief Invalid channel group requested */
#define DIO_E_PARAM_INVALID_GROUP_ID       ((uint8)0x1FU)
/** @brief API service called with NULL pointer */
#define DIO_E_PARAM_POINTER                ((uint8)0x20U)
/** @brief API service called with invalid level */
#define DIO_E_PARAM_LEVEL                  ((uint8)0x21U)
/** @brief API service called with invalid configuration */
#define DIO_E_PARAM_CONFIG                 ((uint8)0xF0U)

/* ========================================================================== */
/*                            FUNCTION PROTOTYPES                             */
/* ========================================================================== */

/**
 * @brief       Returns the value of the specified DIO channel.
 * @details     Reads the physical input/output level of a single pin.
 * @param[in]   ChannelId  ID of DIO channel.
 * @return      Dio_LevelType  STD_HIGH or STD_LOW.
 * @implements  SWS_Dio_00133, SWS_Dio_00027, SWS_Dio_00089
 */
Dio_LevelType Dio_ReadChannel(Dio_ChannelType ChannelId);

/**
 * @brief       Sets the level of a DIO channel.
 * @details     Sets the output level of a single pin to STD_HIGH or STD_LOW.
 * @param[in]   ChannelId  ID of DIO channel.
 * @param[in]   Level      Value to be written (STD_HIGH or STD_LOW).
 * @implements  SWS_Dio_00134, SWS_Dio_00028, SWS_Dio_00089
 */
void Dio_WriteChannel(Dio_ChannelType ChannelId, Dio_LevelType Level);

/**
 * @brief       Returns the level of all channels of configured port.
 * @details     Reads all pins of a single GPIO port simultaneously.
 * @param[in]   PortId  ID of DIO Port.
 * @return      Dio_PortLevelType  Level of all channels of the specified port.
 * @implements  SWS_Dio_00135, SWS_Dio_00031, SWS_Dio_00089
 */
Dio_PortLevelType Dio_ReadPort(Dio_PortType PortId);

/**
 * @brief       Sets the level of a configured port.
 * @details     Writes all pins of a single GPIO port simultaneously.
 * @param[in]   PortId  ID of DIO Port.
 * @param[in]   Level   Value to be written to all pins of the port.
 * @implements  SWS_Dio_00136, SWS_Dio_00034, SWS_Dio_00089
 */
void Dio_WritePort(Dio_PortType PortId, Dio_PortLevelType Level);

/**
 * @brief       Reads a subset of the adjoining pins of a port (channel group).
 * @details     Reads group pins using mask and shift configured in the group structure.
 * @param[in]   ChannelGroupIdPtr  Pointer to channel group configuration.
 * @return      Dio_PortLevelType  Level of the subset of pins, right-aligned.
 * @implements  SWS_Dio_00137, SWS_Dio_00037, SWS_Dio_00089
 */
Dio_PortLevelType Dio_ReadChannelGroup(const Dio_ChannelGroupType * ChannelGroupIdPtr);

/**
 * @brief       Sets a subset of the adjoining pins of a port (channel group).
 * @details     Writes group pins using mask and shift without altering unmasked pins.
 * @param[in]   ChannelGroupIdPtr  Pointer to channel group configuration.
 * @param[in]   Level              Value to be written to the channel group.
 * @implements  SWS_Dio_00138, SWS_Dio_00040, SWS_Dio_00089
 */
void Dio_WriteChannelGroup(const Dio_ChannelGroupType * ChannelGroupIdPtr, Dio_PortLevelType Level);

/**
 * @brief       Service to get the version information of this module.
 * @details     Returns vendor ID, module ID, and software/AUTOSAR version numbers.
 * @param[out]  versioninfo  Pointer to location where version info is stored.
 * @implements  SWS_Dio_00139, SWS_Dio_00114
 */
void Dio_GetVersionInfo(Std_VersionInfoType * versioninfo);

/**
 * @brief       Service to flip (invert) the level of a channel and return the new level.
 * @details     Inverts channel state from STD_HIGH to STD_LOW or vice versa.
 * @param[in]   ChannelId  ID of DIO channel.
 * @return      Dio_LevelType  New level of channel after flip.
 * @implements  SWS_Dio_00190, SWS_Dio_00191
 */
Dio_LevelType Dio_FlipChannel(Dio_ChannelType ChannelId);

/**
 * @brief       Service to set the level of a port using a mask.
 * @details     Only bits corresponding to set mask bits are updated on the port.
 * @param[in]   PortId  ID of DIO Port.
 * @param[in]   Level   Value to be written to masked pins.
 * @param[in]   Mask    Mask defining which pins shall be modified.
 * @implements  SWS_Dio_00192, SWS_Dio_00193
 */
void Dio_MaskedWritePort(Dio_PortType PortId, Dio_PortLevelType Level, Dio_PortLevelType Mask);

#ifdef __cplusplus
}
#endif

#endif /* DIO_H */
```

---

### FILE: STM32F407VG/MCAL/00_MCAL-HLD/Dio/src/Dio.c
```c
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
```

---

### CMAKE_UPDATE
Các file và thư mục HLD cần được đăng ký vào hệ thống CMake build system:

- **Include Directories:**
  - `STM32F407VG/MCAL/00_MCAL-HLD/Dio/include/`

- **Source Files:**
  - `STM32F407VG/MCAL/00_MCAL-HLD/Dio/src/Dio.c`