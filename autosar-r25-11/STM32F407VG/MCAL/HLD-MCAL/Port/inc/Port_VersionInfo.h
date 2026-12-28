/**
 * ====================================================================================================================
 * Project Name     : AUTOSAR MCAL
 * Microcontrollers : STM32F407VG
 * Technical Ref    : AUTOSAR_CP_SWS_PortDriver.pdf (R25-11)
 * File Name        : Port_VersionInfo.h
 * Module           : Port
 * Author           : HaoNP
 * Company          : H-Car Autosar Technology Inc.
 * ====================================================================================================================
 * @file    Port_VersionInfo.h
 * @brief   Module metadata and AUTOSAR release version definitions for Port Driver.
 * ====================================================================================================================
 */

#ifndef PORT_VERSIONINFO_H
#define PORT_VERSIONINFO_H

#ifdef __cplusplus
extern "C" {
#endif

/* ====================================================================================================================
 *                                           VERSION & METADATA CONSTANTS
 * ==================================================================================================================== */

/** @brief Vendor ID based on AUTOSAR allocations */
#define PORT_VENDOR_ID                     (0x000FU)

/** @brief AUTOSAR BSW Module ID for Port Driver (Standard ID: 124 = 0x7C) */
#define PORT_MODULE_ID                     (0x007CU)

/** @brief AUTOSAR Specification Release Major Version */
#define PORT_AR_RELEASE_MAJOR_VERSION      (25U)

/** @brief AUTOSAR Specification Release Minor Version */
#define PORT_AR_RELEASE_MINOR_VERSION      (11U)

/** @brief AUTOSAR Specification Release Revision Version */
#define PORT_AR_RELEASE_REVISION_VERSION   (0U)

/** @brief Module Software Implementation Major Version */
#define PORT_SW_MAJOR_VERSION              (1U)

/** @brief Module Software Implementation Minor Version */
#define PORT_SW_MINOR_VERSION              (0U)

/** @brief Module Software Implementation Patch Version */
#define PORT_SW_PATCH_VERSION              (0U)

#ifdef __cplusplus
}
#endif

#endif /* PORT_VERSIONINFO_H */
