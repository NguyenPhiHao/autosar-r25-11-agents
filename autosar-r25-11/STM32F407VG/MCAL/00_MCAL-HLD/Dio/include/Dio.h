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
