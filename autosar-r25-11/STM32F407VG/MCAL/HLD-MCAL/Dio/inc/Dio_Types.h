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
