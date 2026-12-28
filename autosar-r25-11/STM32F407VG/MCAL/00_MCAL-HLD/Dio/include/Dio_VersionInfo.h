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
