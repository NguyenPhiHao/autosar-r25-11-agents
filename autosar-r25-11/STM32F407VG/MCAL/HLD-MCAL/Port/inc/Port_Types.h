/**
 * ====================================================================================================================
 * Project Name     : AUTOSAR MCAL
 * Microcontrollers : STM32F407VG
 * Technical Ref    : AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)
 * File Name        : Port_Types.h
 * Module           : Port
 * Author           : HaoNP
 * Company          : H-Car Autosar Technology Inc.
 * ====================================================================================================================
 * @file    Port_Types.h
 * @brief   Type definitions and structures for the AUTOSAR Port Driver.
 * ====================================================================================================================
 */

#ifndef PORT_TYPES_H
#define PORT_TYPES_H

#ifdef __cplusplus
extern "C" {
#endif

/* ====================================================================================================================
 *                                                 INCLUDES
 * ==================================================================================================================== */
#include "Std_Types.h"
#include "Port_Ipc_Types.h"

/* ====================================================================================================================
 *                                            TYPE DEFINITIONS
 * ==================================================================================================================== */

/**
 * @brief Port Driver internal module initialization state.
 */
typedef enum
{
    PORT_STATE_UNINIT = 0x00U,  /**< Driver is not initialized */
    PORT_STATE_INIT   = 0x01U   /**< Driver is initialized */
} Port_ModuleStateType;

/**
 * @brief Symbolic name / identifier representing a pin.
 * @implements SWS_Port_00229
 */
typedef uint16 Port_PinType;

/**
 * @brief Possible direction of a port pin.
 * @implements SWS_Port_00230
 */
typedef enum
{
    PORT_PIN_IN  = 0x00U,       /**< Sets port pin as input */
    PORT_PIN_OUT = 0x01U        /**< Sets port pin as output */
} Port_PinDirectionType;

/**
 * @brief Pin mode type representing alternative functions and port configurations.
 * @implements SWS_Port_00231
 */
typedef uint8 Port_PinModeType;

/**
 * @brief Pin specific configuration parameter structure.
 * @implements ECUC_Port_00118
 */
typedef struct
{
    Port_PinType          PinId;                    /**< Numerical ID of the pin */
    Port_PinDirectionType Direction;                /**< Initial pin direction */
    boolean               DirectionChangeable;      /**< Direction changeable during runtime */
    Port_PinModeType      InitialMode;              /**< Initial operating mode */
    boolean               ModeChangeable;           /**< Mode changeable during runtime */
    uint8                 InitialLevel;             /**< Initial logic level for output */
    Port_Ip_PortType      HwPort;                   /**< Physical hardware port instance */
    uint8                 HwPin;                    /**< Physical pin index (0..15) */
    Port_Ip_PullType      PullConfig;               /**< Pull-up / pull-down configuration */
    Port_Ip_SpeedType     SpeedConfig;              /**< Slew-rate / speed configuration */
    uint8                 AlternateFunction;        /**< Alternate function index (AF0..AF15) */
} Port_PinConfigType;

/**
 * @brief External data structure containing the initialization data for the Port Driver.
 * @implements SWS_Port_00228
 */
typedef struct
{
    uint16                    NumberOfPins;         /**< Total number of configured port pins */
    const Port_PinConfigType* PinConfigPtr;         /**< Pointer to array of pin configuration */
    const void*               CoreList_ptr;         /**< Multi-core configuration reference */
} Port_ConfigType;

#ifdef __cplusplus
}
#endif

#endif /* PORT_TYPES_H */
