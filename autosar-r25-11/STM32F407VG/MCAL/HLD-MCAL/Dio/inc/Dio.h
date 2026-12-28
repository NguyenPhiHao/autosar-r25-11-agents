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
