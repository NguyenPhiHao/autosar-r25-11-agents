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
