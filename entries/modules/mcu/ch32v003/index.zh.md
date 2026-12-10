## 概述

**CH32V003** 是 WCH 32 位 RISC-V 微控制器，具有 16 KB Flash、2 KB SRAM、10 位 ADC、定时器、USART、I²C、SPI 和单线 `SWIO` 编程/调试。它在 2.7–5.5 V 电源下最高运行 48 MHz。可访问的 GPIO 和外设信号数量取决于封装。

下方引脚表遵循 [WCH 编写的 CH32V003 数据手册](https://www.makerwitawat.com/wp-content/uploads/2023/05/CH32V003DS0.pdf)。机器可读的 `ic` 引脚图针对 **CH32V003J4M6 SOP-8**；单独的 `tssop20` 引脚图涵盖 **CH32V003F4P6**。

## CH32V003J4M6 SOP-8 引脚图

| 引脚 | 信号 | 有用功能 |
|---|---|---|
| 1 | `PD6 / PA1` | 共享封装引线：PD6 可为 USART RX 或 ADC6；PA1 可为 ADC1 或振荡器输入。通过器件配置选择功能。 |
| 2 | `VSS` | 地。 |
| 3 | `PA2` | GPIO、ADC0、振荡器输出或定时器输出。 |
| 4 | `VDD` | 正电源。 |
| 5 | `PC1` | GPIO、I²C SDA 或 SPI NSS。 |
| 6 | `PC2` | GPIO、I²C SCL、USART RTS 或定时器刹车输入。 |
| 7 | `PC4` | GPIO、ADC2、定时器输出或时钟输出。 |
| 8 | `PD4 / PD5 / PD1` | 共享封装引线，可选功能包括 SPI 时钟、USART TX、ADC5/7 和 `PD1/SWIO`。请保持可访问以便编程。 |

SOP-8 有六个外部 I/O 引线，即使引脚 1 和 8 暴露多个内部端口功能。共享引线上的别名**不是独立物理引脚**。分配外设前请检查数据手册的备用功能和重映射表。

## CH32V003F4P6 TSSOP-20 引脚图

| 引脚 | 信号 | 主要功能 |
|---|---|---|
| 1 | `PD4` | GPIO、ADC7、USART 时钟、定时器输入。 |
| 2 | `PD5` | GPIO、USART TX、ADC5。 |
| 3 | `PD6` | GPIO、USART RX、ADC6。 |
| 4 | `PD7` | GPIO 或低电平有效复位。 |
| 5 | `PA1` | GPIO、ADC1、振荡器输入。 |
| 6 | `PA2` | GPIO、ADC0、振荡器输出。 |
| 7 | `VSS` | 地。 |
| 8 | `PD0` | GPIO、定时器互补输出。 |
| 9 | `VDD` | 正电源。 |
| 10 | `PC0` | GPIO、定时器输出。 |
| 11 | `PC1` | GPIO、I²C SDA、SPI NSS。 |
| 12 | `PC2` | GPIO、I²C SCL、USART RTS。 |
| 13 | `PC3` | GPIO、定时器输出。 |
| 14 | `PC4` | GPIO、ADC2、时钟输出。 |
| 15 | `PC5` | GPIO、SPI SCK。 |
| 16 | `PC6` | GPIO、SPI MOSI。 |
| 17 | `PC7` | GPIO、SPI MISO。 |
| 18 | `PD1` | GPIO 和单线 `SWIO` 编程/调试。 |
| 19 | `PD2` | GPIO、ADC3、定时器输出。 |
| 20 | `PD3` | GPIO、ADC4、定时器输出。 |

## 电源与编程

在 `VDD` 和 `VSS` 附近放置陶瓷去耦电容。将兼容 WCH 的编程器连接到地、目标电源参考和 `SWIO`。在 TSSOP-20 上，`SWIO` 是引脚 18；在 SOP-8 上，它与其他功能共用引脚 8。避免将该引线硬连接到会阻止编程器驱动它的电路。

20 引脚封装暴露专用 SPI 引脚。八引脚封装不暴露相同的 SPI 数据引脚，因此规划外设连接前请检查封装可用性。
