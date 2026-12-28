Dưới đây là toàn bộ mã nguồn HLD (High-Level Driver) cho module **Dio** thuộc kiến trúc MCAL AUTOSAR Classic Release **R25-11** trên vi điều khiển **STM32F407VG**.

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/inc/Dio_VersionInfo.h
```c
/*==================================================================================================
*   Project              : AUTOSAR MCAL
*   Platform             : ARM Cortex-M4
*   Peripheral           : GPIO (STM32F407VG)
*   Dependencies         : None
*
*   Autosar Version      : R25-11
*   Autosar Revision     : ARL_RELEASE_REVISION_VERSION 0U
*   Autosar Conf.Variant :
*   SW Version           : 1.0.0
*   Build Version        : 1.0.0
*
*   Technical Ref        : AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)
*   Author               : HaoNP
*   Company              : H-Car Autosar Technology Inc.
==================================================================================================*/

#ifndef DIO_VERSIONINFO_H
#define DIO_VERSIONINFO_H

#ifdef __cplusplus
extern "C"{
#endif

/*==================================================================================================
*                                        INCLUDE FILES
==================================================================================================*/

/*==================================================================================================
*                                 SOURCE FILE VERSION INFORMATION
==================================================================================================*/
/** @brief Vendor ID according to AUTOSAR database */
#define DIO_VENDOR_ID                     (15U)

/** @brief DIO Module ID according to AUTOSAR SWS */
#define DIO_MODULE_ID                     (120U)

/** @brief AUTOSAR Specification Version Information (R25-11) */
#define DIO_AR_RELEASE_MAJOR_VERSION      (25U)
#define DIO_AR_RELEASE_MINOR_VERSION      (11U)
#define DIO_AR_RELEASE_REVISION_VERSION   (0U)

/** @brief Software Module Version Information */
#define DIO_SW_MAJOR_VERSION              (1U)
#define DIO_SW_MINOR_VERSION              (0U)
#define DIO_SW_PATCH_VERSION              (0U)

#ifdef __cplusplus
}
#endif

#endif /* DIO_VERSIONINFO_H */
```

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/inc/Dio_Types.h
```c
/*==================================================================================================
*   Project              : AUTOSAR MCAL
*   Platform             : ARM Cortex-M4
*   Peripheral           : GPIO (STM32F407VG)
*   Dependencies         : Dio_Ipc_Types.h
*
*   Autosar Version      : R25-11
*   Technical Ref        : AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)
*   Author               : HaoNP
*   Company              : H-Car Autosar Technology Inc.
==================================================================================================*/

#ifndef DIO_TYPES_H
#define DIO_TYPES_H

#ifdef __cplusplus
extern "C"{
#endif

/*==================================================================================================
*                                        INCLUDE FILES
==================================================================================================*/
#include "Std_Types.h"
#include "Dio_Ipc_Types.h"

/*==================================================================================================
*                               STRUCTURES AND OTHER TYPEDEFS
==================================================================================================*/

/**
* @brief Type for numeric ID of a DIO channel.
* @implements SWS_Dio_00182
*/
typedef uint16 Dio_ChannelType;

/**
* @brief Type for numeric ID of a DIO port.
* @implements SWS_Dio_00183
*/
typedef uint8 Dio_PortType;

/**
* @brief Type for physical level of a DIO channel. STD_LOW (0x00) or STD_HIGH (0x01).
* @implements SWS_Dio_00184
*/
typedef uint8 Dio_LevelType;

/**
* @brief Type for level of a DIO port (bitmap representing channel states).
* @implements SWS_Dio_00185
*/
typedef uint16 Dio_PortLevelType;

/**
* @brief Structure for a DIO channel group configuration.
* @implements SWS_Dio_00186
*/
typedef struct
{
    /** @brief Mask specifying channel group positioning within port */
    Dio_PortLevelType mask;
    /** @brief Bit position offset from LSB */
    uint8 offset;
    /** @brief Port identifier of the channel group */
    Dio_PortType port;
} Dio_ChannelGroupType;

/**
* @brief Type for initialization configuration structure owner.
* @implements SWS_Dio_00187
*/
typedef struct
{
    /** @brief Dummy field for post-build configuration alignment */
    uint8 reserved;
} Dio_ConfigType_Owner;

/**
* @brief Type for post-build configuration parameter container.
* @implements SWS_Dio_00187
*/
typedef Dio_ConfigType_Owner Dio_ConfigType;

#ifdef __cplusplus
}
#endif

#endif /* DIO_TYPES_H */
```

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/inc/Dio.h
```c
/*==================================================================================================
*   Project              : AUTOSAR MCAL
*   Platform             : ARM Cortex-M4
*   Peripheral           : GPIO (STM32F407VG)
*   Dependencies         : Dio_Ipc.h, Dio_Cfg.h, Dio_Types.h, Dio_VersionInfo.h
*
*   Autosar Version      : R25-11
*   Technical Ref        : AUTOSAR_CP_SWS_DioDriver.pdf (R25-11)
*   Author               : HaoNP
*   Company              : H-Car Autosar Technology Inc.
==================================================================================================*/

#ifndef DIO_H
#define DIO_H

#ifdef __cplusplus
extern "C"{
#endif

/*==================================================================================================
*                                        INCLUDE FILES
==================================================================================================*/
#include "Dio_Types.h"
#include "Dio_Cfg.h"
#include "Dio_Ipc.h"
#include "Dio_VersionInfo.h"

/*==================================================================================================
*                                  FILE VERSION CHECK
==================================================================================================*/
#if (DIO_VENDOR_ID != DIO_VENDOR_ID_IPC)
    #error "Dio.h and Dio_Ipc.h have different vendor ids"
#endif

/*==================================================================================================
*                                        CONSTANTS
==================================================================================================*/

/**
* @brief Development Error Detector (DET) Error Codes
* @implements SWS_Dio_00175, SWS_Dio_00176, SWS_Dio_00177, SWS_Dio_00178, SWS_Dio_00179
*/
#define DIO_E_PARAM_CONFIG               ((uint8)0xF0U)
#define DIO_E_PARAM_INVALID_CHANNEL_ID    ((uint8)0x0AU)
#define DIO_E_PARAM_INVALID_PORT_ID       ((uint8)0x14U)
#define DIO_E_PARAM_INVALID_GROUP_ID      ((uint8)0x1FU)
#define DIO_E_PARAM_POINTER              ((uint8)0x20U)
#define DIO_E_PARAM_LEVEL                ((uint8)0x21U)

/**
* @brief AUTOSAR Service IDs for DIO Driver APIs
*/
#define DIO_SID_READCHANNEL              ((uint8)0x00U)
#define DIO_SID_WRITECHANNEL             ((uint8)0x01U)
#define DIO_SID_READPORT                 ((uint8)0x02U)
#define DIO_SID_WRITEPORT                ((uint8)0x03U)
#define DIO_SID_READCHANNELGROUP         ((uint8)0x04U)
#define DIO_SID_WRITECHANNELGROUP        ((uint8)0x05U)
#define DIO_SID_FLIPCHANNEL              ((uint8)0x11U)
#define DIO_SID_GETVERSIONINFO           ((uint8)0x12U)
#define DIO_SID_MASKEDWRITEPORT          ((uint8)0x13U)

/** @brief Module Instance ID */
#define DIO_INSTANCE                     ((uint8)0x00U)

/*==================================================================================================
*                                    FUNCTION PROTOTYPES
==================================================================================================*/

#define DIO_START_SEC_CODE
#include "MemMap.h"

/**
* @brief        Returns the value of the specified DIO channel.
* @details      Reads the physical level of the specified DIO channel.
* @param[in]    ChannelId  ID of DIO channel.
* @return       Dio_LevelType  STD_HIGH or STD_LOW.
* @implements   SWS_Dio_00133, SWS_Dio_00027, SWS_Dio_00051
*/
Dio_LevelType Dio_ReadChannel
(
    Dio_ChannelType ChannelId
);

/**
* @brief        Sets the level of a DIO channel.
* @details      Sets the output level of the specified DIO channel to HIGH or LOW.
* @param[in]    ChannelId  ID of DIO channel.
* @param[in]    Level      Value to be written (STD_HIGH or STD_LOW).
* @implements   SWS_Dio_00134, SWS_Dio_00028, SWS_Dio_00051
*/
void Dio_WriteChannel
(
    Dio_ChannelType ChannelId,
    Dio_LevelType Level
);

/**
* @brief        Returns the level of the specified DIO port.
* @details      Reads the level of all channels configured in the specified DIO port.
* @param[in]    PortId     ID of DIO Port.
* @return       Dio_PortLevelType  Level of all channels on the port.
* @implements   SWS_Dio_00135, SWS_Dio_00031
*/
Dio_PortLevelType Dio_ReadPort
(
    Dio_PortType PortId
);

/**
* @brief        Sets the level of a DIO port.
* @details      Sets the levels of all channels on the specified port.
* @param[in]    PortId     ID of DIO Port.
* @param[in]    Level      Value to be written to the port.
* @implements   SWS_Dio_00136, SWS_Dio_00034
*/
void Dio_WritePort
(
    Dio_PortType PortId,
    Dio_PortLevelType Level
);

/**
* @brief        Reads a subset of the adjoining bits of a port (Channel Group).
* @details      Reads a contiguous channel group from a port using mask and offset.
* @param[in]    ChannelGroupIdPtr  Pointer to channel group structure configuration.
* @return       Dio_PortLevelType  Level of the channel group.
* @implements   SWS_Dio_00137, SWS_Dio_00037
*/
Dio_PortLevelType Dio_ReadChannelGroup
(
    const Dio_ChannelGroupType * ChannelGroupIdPtr
);

/**
* @brief        Sets a subset of the adjoining bits of a port (Channel Group).
* @details      Writes a contiguous channel group to a port without modifying remaining bits.
* @param[in]    ChannelGroupIdPtr  Pointer to channel group structure configuration.
* @param[in]    Level              Value to be written to the channel group.
* @implements   SWS_Dio_00138, SWS_Dio_00040
*/
void Dio_WriteChannelGroup
(
    const Dio_ChannelGroupType * ChannelGroupIdPtr,
    Dio_PortLevelType Level
);

/**
* @brief        Returns the version information of this module.
* @details      Returns version information such as vendor ID, module ID, SW version.
* @param[out]   versioninfo  Pointer to location where version info will be stored.
* @implements   SWS_Dio_00139, SWS_Dio_00114
*/
void Dio_GetVersionInfo
(
    Std_VersionInfoType * versioninfo
);

/**
* @brief        Flips the level of a channel and returns the new level.
* @details      Inverts the output level of a DIO channel.
* @param[in]    ChannelId  ID of DIO channel.
* @return       Dio_LevelType  STD_HIGH or STD_LOW (new level).
* @implements   SWS_Dio_00190, SWS_Dio_00191
*/
Dio_LevelType Dio_FlipChannel
(
    Dio_ChannelType ChannelId
);

/**
* @brief        Sets the level of a port using a mask.
* @details      Sets levels of port channels masked by the Mask parameter.
* @param[in]    PortId     ID of DIO Port.
* @param[in]    Level      Value to be written to masked pins.
* @param[in]    Mask       Channels mask to select channels for updating.
* @implements   SWS_Dio_00192, SWS_Dio_00193
*/
void Dio_MaskedWritePort
(
    Dio_PortType PortId,
    Dio_PortLevelType Level,
    Dio_PortLevelType Mask
);

#define DIO_STOP_SEC_CODE
#include "MemMap.h"

#ifdef __cplusplus
}
#endif

#endif /* DIO_H */
```

---

### FILE: STM32F407VG/MCAL/HLD-MCAL/Dio/src/Dio.c
```c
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
```

---

### CMAKE_UPDATE

Các file/thư mục cần cập nhật vào `CMakeLists.txt`:

1. **Include Directories:**
   - `STM32F407VG/MCAL/HLD-MCAL/Dio/inc`

2. **Source Files:**
   - `STM32F407VG/MCAL/HLD-MCAL/Dio/src/Dio.c`