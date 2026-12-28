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
