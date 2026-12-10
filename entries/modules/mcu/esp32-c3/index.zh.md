## 概述

**ESP32-C3** 是一款单核 160 MHz RISC-V 微控制器，具有 2.4 GHz Wi-Fi、蓝牙 5 LE、400 KB SRAM 和 USB Serial/JTAG。本条目描述带外露接地焊盘的 **32 引线 QFN 芯片**俯视图。它不使用开发板的排针编号。裸 ESP32-C3 需要外部 SPI flash；一些相关芯片变体在封装内集成 flash。

## QFN-32 引线图

| 引线 | 信号 | 用途 |
|---|---|---|
| 1 | `LNA_IN` | 到天线网络的 2.4 GHz RF 路径 |
| 2, 3 | `VDD3P3` | 主 3.3 V 电源 |
| 4, 5 | `XTAL_32K_P / GPIO0`、`XTAL_32K_N / GPIO1` | 可选 32 kHz 晶振、GPIO 或 ADC1 通道 0–1 |
| 6, 8 | `GPIO2`、`GPIO3` | GPIO 和 ADC1 通道 2–3；GPIO2 是启动配置引脚 |
| 7 | `CHIP_EN` | 芯片使能/复位输入 |
| 9, 10, 12, 13 | `MTMS / GPIO4`、`MTDI / GPIO5`、`MTCK / GPIO6`、`MTDO / GPIO7` | JTAG 或 GPIO |
| 11 | `VDD3P3_RTC` | RTC 电源域 |
| 14–16 | `GPIO8`、`GPIO9`、`GPIO10` | GPIO；GPIO8 和 GPIO9 具有启动配置作用 |
| 17 | `VDD3P3_CPU` | CPU 电源域 |
| 18 | `VDD_SPI / GPIO11` | Flash 电源或配置的 GPIO 功能 |
| 19–24 | `SPIHD / GPIO12`、`SPIWP / GPIO13`、`SPICS0 / GPIO14`、`SPICLK / GPIO15`、`SPID / GPIO16`、`SPIQ / GPIO17` | 裸芯片上的 SPI0/1 flash 接口 |
| 25, 26 | `GPIO18 / USB_D-`、`GPIO19 / USB_D+` | GPIO 或 USB Serial/JTAG 数据对 |
| 27, 28 | `U0RXD / GPIO20`、`U0TXD / GPIO21` | UART0 接收/发送或 GPIO |
| 29, 30 | `XTAL_N`、`XTAL_P` | 主晶振连接 |
| 31, 32 | `VDDA` | 模拟电源 |
| 33 | `GND` 外露焊盘 | 封装下方的接地和散热焊盘 |

在 Espressif 的俯视图中，引线编号沿封装逆时针排列。16-GPIO 的 FH4X 和 FH4AZ 变体将引线 19–24 留为未键合；设计 PCB 前请检查确切可订购零件。

## 设计说明

- 在数据手册 **3.0–3.6 V** 工作范围内为所需电源域供电，并将每个域靠近其引脚去耦。GPIO 是 3.3 V 域信号，不是 5 V 输入。
- 裸芯片需要从 `LNA_IN` 开始的合适天线匹配路径、主晶振和可启动的 flash 连接。ESP32-C3 模块或开发板已包含其中一些零件，并引出不同的连接器引脚。
- `GPIO2`、`GPIO8` 和 `GPIO9` 是启动配置引脚。它们在复位前后的电平影响启动行为；请检查所连接电路和数据手册的启动配置表。
- USB Serial/JTAG 使用 `GPIO18` 和 `GPIO19`；UART0 默认使用引线 27 和 28。引脚复用可以将许多外设功能分配到 GPIO，但受 flash、USB 和启动限制约束。

封装图纸、变体比较、电源方案和 PCB 建议请参见 [Espressif ESP32-C3 系列数据手册](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf)。
