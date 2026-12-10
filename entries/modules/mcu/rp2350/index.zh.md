## 概述

**RP2350** 系列提供两种可选 CPU 架构：双 Arm Cortex-M33 核心或双 Hazard3 RISC-V 核心。它具有 520 KB 片上 SRAM、三个 PIO 块共 12 个状态机、USB 1.1 主机/设备硬件和外部 QSPI flash 接口。RP2354 变体包含封装内 flash。本条目引脚图针对 **60 引脚 QFN RP2350A/RP2354A**。80 引脚 B 变体引出额外 GPIO 和 ADC 输入，引线编号不同。

## 快速参考

| 参数 | RP2350A / RP2354A |
|---|---|
| 最大 CPU 时钟 | 150 MHz |
| SRAM | 520 KB |
| 用户 GPIO | 30（GPIO0–GPIO29） |
| 外部 ADC 输入 | 四个（GPIO26–GPIO29） |
| PIO | 三个块，每块四个状态机 |
| 封装 | QFN-60，7 × 7 mm，带外露接地焊盘 |
| 程序存储 | RP2350A 使用外部 QSPI flash；RP2354A 包含 2 MB flash |

## 引脚组

| 引线 | 功能 | 连接指导 |
|---|---|---|
| 1、11、20、30、38、45 | IOVDD | I/O 电源引脚；按参考设计分别连接和去耦。 |
| 6、23、39 | DVDD | 核心域电源连接；遵循数据手册中的稳压器和去耦电路。 |
| 44 | ADC_AVDD | ADC 模拟电源；为低噪声滤波和去耦。 |
| 21、22 | XIN、XOUT | 外部晶振或时钟源连接。 |
| 24、25、26 | SWCLK、SWDIO、RUN | 调试时钟/数据和低电平有效运行/复位。调试期间保持可访问。 |
| 40–43 | GPIO26–GPIO29 | GPIO 或 ADC0–ADC3 输入。 |
| 46–50 | VREG_AVDD、VREG_PGND、VREG_LX、VREG_VIN、VREG_FB | 内部稳压器电源、地、开关、输入和反馈电路。复制推荐的稳压器布局。 |
| 51–53 | USB_DM、USB_DP、USB_OTP_VDD | USB 数据对和 USB/OTP 电源。遵循 USB 电源和布线指导。 |
| 54–60 | QSPI_IOVDD 和 QSPI 信号 | 外部 flash 电源和串行 flash 接口。 |
| 外露焊盘 | GND | 按封装规定连接到接地平面。 |

## 设计说明

- Raspberry Pi Pico 2 包含稳压器、flash、USB 连接器和 40 引脚板级排针。其排针编号不是 RP2350 封装引线编号。
- RP2350B/RP2354B 使用 QFN-80 封装，引出 GPIO30–GPIO47 和另外四个外部 ADC 输入；请使用其自己的封装引脚图。
- 使用 Raspberry Pi 参考电路和布局指导布线开关稳压器和 flash 信号。稳定启动取决于 flash 接口及其电源。
- 选择上拉电阻或输入电路时，请检查硅片修订版和当前数据手册勘误。
