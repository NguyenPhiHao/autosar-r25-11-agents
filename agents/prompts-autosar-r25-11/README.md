# 1-to-1 MCAL Module Prompts (13 Modules — 130 Files)

Bổ sung đủ 13 module MCAL còn lại (song song với `port` và `dio` đã có sẵn) theo đúng cấu trúc `autosar-{HLD,IPC,IP}/<module>/{inc,src}/`.

| Module | Module ID Hint | SWS PDF (R25-11) | RM0090 Pages | STM32F407VG Peripherals |
| :--- | :--- | :--- | :--- | :--- |
| `Mcu` | `101U` | `AUTOSAR_CP_SWS_MCUDriver.pdf` | `104-160` | RCC, PWR, FLASH ACR, SCB->AIRCR |
| `Gpt` | `100U` | `AUTOSAR_CP_SWS_GPTDriver.pdf` | `590-650` | TIM2, TIM3, TIM4, TIM5 |
| `Adc` | `123U` | `AUTOSAR_CP_SWS_ADCDriver.pdf` | `385-430` | ADC1, ADC2, ADC3, ADC_CCR |
| `Pwm` | `121U` | `AUTOSAR_CP_SWS_PWMDriver.pdf` | `520-590` | TIM1, TIM8, TIM2-TIM5 (OC/PWM mode) |
| `Icu` | `122U` | `AUTOSAR_CP_SWS_ICUDriver.pdf` | `520-590` | TIM2-TIM5 / TIM1, TIM8 (Input Capture) |
| `Ocu` | `125U` | `AUTOSAR_CP_SWS_OCUDriver.pdf` | `520-590` | TIM1-TIM5, TIM8 (Output Compare) |
| `Spi` | `83U` | `AUTOSAR_CP_SWS_SPIHandlerDriver.pdf` | `855-920` | SPI1 (APB2), SPI2 (APB1), SPI3 (APB1) |
| `Can` | `80U` | `AUTOSAR_CP_SWS_CANDriver.pdf` | `1075-1125` | CAN1 (master), CAN2 (slave) |
| `I2c` | `255U` | `AUTOSAR_CP_SWS_I2CDriver.pdf` | `830-875` | I2C1, I2C2, I2C3 |
| `Lin` | `82U` | `AUTOSAR_CP_SWS_LINDriver.pdf` | `965-1015` | USART1-3, UART4-5, USART6 (LIN mode) |
| `Wdg` | `102U` | `AUTOSAR_CP_SWS_WatchdogDriver.pdf` | `695-720` | IWDG (LSI 32kHz), WWDG (APB1) |
| `Fls` | `92U` | `AUTOSAR_CP_SWS_FlashDriver.pdf` | `73-103` | FLASH (1MB internal, Sectors 0-11) |
| `Eth` | `88U` | `AUTOSAR_CP_SWS_EthernetDriver.pdf` | `1130-1210` | ETH MAC + DMA (RMII/MII) |
