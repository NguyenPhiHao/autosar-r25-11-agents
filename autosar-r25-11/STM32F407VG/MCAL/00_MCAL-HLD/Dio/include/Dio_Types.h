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
