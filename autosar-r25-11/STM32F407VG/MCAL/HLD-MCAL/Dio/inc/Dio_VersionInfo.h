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
