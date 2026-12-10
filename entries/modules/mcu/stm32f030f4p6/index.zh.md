## 概述

**STM32F030F4P6** 是由 STMicroelectronics 制造的经济型 32 位 ARM Cortex-M0 微控制器。它采用紧凑、可手工焊接的 20 引脚 **TSSOP-20** 封装，将 32 位处理能力和先进外设带入入门级和对价格敏感的硬件设计。

STM32F030F4P6 以高达 **$48\text{ MHz}$** 的时钟速度运行，具备 **$16\text{ KB}$ Flash 存储器**、**$4\text{ KB}$ SRAM**、**11 通道 12 位 $1.0\ \mu\text{s}$ ADC**、一个带 6 个 PWM 通道和死区生成功能的 16 位高级电机控制定时器，以及硬件串行外设（支持快速模式增强版 1MHz 的 I2C、最高 18 Mbit/s 的 SPI 和 USART）。它被广泛用于创客项目中的迷你四轴飞行器调速器（BLHeli 电调）、智能 LED 驱动器、传感器接口以及紧凑的自定义转接板。

## 快速参考

| | |
|---|---|
| **CPU 内核** | ARM 32 位 Cortex-M0 RISC |
| **封装** | 20 引脚 TSSOP（TSSOP-20 / 6.5 x 4.4 mm） |
| **最大时钟频率** | $48\text{ MHz}$ |
| **Flash 存储器** | $16\text{ KB}$ 非易失性程序存储 |
| **SRAM** | $4\text{ KB}$，带奇偶校验 |
| **电源电压范围** | $2.4\text{ V}$ 至 $3.6\text{ V}$ DC（标称 $3.3\text{ V}$） |
| **GPIO 数量** | 15 个 I/O（其中最多 12 个耐 5V） |
| **ADC** | 12 位分辨率，$1.0\ \mu\text{s}$ 转换时间（最多 11 个通道） |
| **高级定时器** | 1x 16 位电机控制定时器（TIM1），带互补 PWM 输出 |
| **通信** | 1x USART、1x SPI（18 Mbps）、1x I2C（快速模式增强版 1MHz） |
| **编程 / 调试** | 串行线调试（SWD：`SWCLK` / `SWDIO`） |

## 引脚排列（TSSOP-20 封装）

```
                       ┌───┴───┐
       (BOOT0) BOOT0  1│ 1   20│ PA14 (SWCLK / USART1_TX)
 (OSC_IN) PF0 / PA0   2│       │19 PA13 (SWDIO / IR_OUT)
(OSC_OUT) PF1 / PA1   3│STM32F0│18 PA10 (USART1_RX / TIM1_CH3)
        (Active-Low) NRST 4│  030F4 │17 PA9  (USART1_TX / TIM1_CH2 / I2C1_SCL)
                VDDA  5│ TSSOP │16 VDD  (Digital Supply +3.3V)
     (ADC_IN0) PA0    6│  -20  │15 VSS  (Ground 0V)
     (ADC_IN1) PA1    7│       │14 PB1  (TIM3_CH4 / TIM1_CH3N)
     (ADC_IN2) PA2    8│       │13 PA7  (ADC_IN7 / TIM1_CH1N / SPI1_MOSI)
     (ADC_IN3) PA3    9│       │12 PA6  (ADC_IN6 / TIM3_CH1 / SPI1_MISO)
     (ADC_IN4) PA4   10│       │11 PA5  (ADC_IN5 / TIM2_CH1 / SPI1_SCK)
                       └───────┘
```

| 引脚 | 名称 | 类型 | 主要复用功能 |
|---|---|---|---|
| 1 | `BOOT0` | 数字输入 | 启动配置（为从 Flash 执行代码，通过 $10\text{ k}\Omega$ 下拉至 GND） |
| 2 | `PF0` / `OSC_IN` | GPIO / 时钟 | 高速外部晶体输入或 GPIO |
| 3 | `PF1` / `OSC_OUT`| GPIO / 时钟 | 高速外部晶体输出或 GPIO |
| 4 | `NRST` | 复位 | 低电平有效的微控制器复位，带内部弱上拉 |
| 5 | `VDDA` | 电源输入 | 模拟电源轨（通过 $100\text{ nF} + 1\ \mu\text{F}$ 旁路连接到 VDD） |
| 6 | `PA0` | GPIO / 模拟 | `ADC_IN0` / `USART1_CTS` / `TIM2_CH1_ETR` |
| 7 | `PA1` | GPIO / 模拟 | `ADC_IN1` / `USART1_RTS` / `TIM2_CH2` |
| 8 | `PA2` | GPIO / 模拟 | `ADC_IN2` / `USART1_TX` / `TIM2_CH3` |
| 9 | `PA3` | GPIO / 模拟 | `ADC_IN3` / `USART1_RX` / `TIM2_CH4` |
| 10 | `PA4` | GPIO / 模拟 | `ADC_IN4` / `SPI1_NSS` / `TIM14_CH1` |
| 11 | `PA5` | GPIO / 模拟 | `ADC_IN5` / `SPI1_SCK` / `TIM2_CH1` |
| 12 | `PA6` | GPIO / 模拟 | `ADC_IN6` / `SPI1_MISO` / `TIM3_CH1` / `TIM1_BKIN` |
| 13 | `PA7` | GPIO / 模拟 | `ADC_IN7` / `SPI1_MOSI` / `TIM3_CH2` / `TIM1_CH1N` |
| 14 | `PB1` | GPIO / 数字 | `TIM3_CH4` / `TIM1_CH3N` / `TIM14_CH1` |
| 15 | `VSS` | 接地 | 公共地参考（$0\text{ V}$） |
| 16 | `VDD` | 电源输入 | 数字核心与 I/O 电源（$+2.4\text{ V}$ 至 $+3.6\text{ V}$） |
| 17 | `PA9` | GPIO / 数字 | `USART1_TX` / `I2C1_SCL` / `TIM1_CH2`（耐 5V） |
| 18 | `PA10` | GPIO / 数字 | `USART1_RX` / `I2C1_SDA` / `TIM1_CH3`（耐 5V） |
| 19 | `PA13` | GPIO / 调试 | `SWDIO`（串行线数据输入/输出） |
| 20 | `PA14` | GPIO / 调试 | `SWCLK`（串行线时钟） |

## 最小电路与编程连接

```
                       +3.3V DC Regulated
                              │
              ┌──────────────┼───────────────┐
              │              │               │
        [Pin 16: VDD]  [Pin 5: VDDA]         │
              │              │          [ 10kΩ Pull-Down ]
       [ 100nF Cap ]  [ 100nF Cap ]          │
              │              │         [Pin 1: BOOT0]
              └──────────────┼───────────────┘
                             │
  ST-Link V2 Debugger        │
  ┌─────────────────┐        │
  │ SWCLK ──────────┼─────────┼──────────────► [Pin 20: PA14 / SWCLK]
  │ SWDIO ──────────┼─────────┼──────────────► [Pin 19: PA13 / SWDIO]
  │ NRST (Optional) ┼─────────┼──────────────► [Pin 4: NRST] ──[ 100nF Cap ]── GND
  │ GND ────────────┼─────────┴──────────────► [Pin 15: VSS] ── Common GND
  └─────────────────┘
```

## 常见错误

- **让 BOOT0 悬空：** 如果引脚 1（`BOOT0`）悬空，MCU 可能在上电时随机进入系统 ROM 的 UART 引导程序，而不是从 Flash 运行用户固件。务必通过 **$10\text{ k}\Omega$ 电阻**将引脚 1 拉至 **GND**。
- **使 VDDA 断开：** 引脚 5（`VDDA`）为内部模拟域和上电复位电路供电。如果 `VDDA` 未连接到 `+3.3V`，芯片将无法启动。请用 $100\text{ nF}$ 旁路电容将引脚 5 直接连接到 `VDD`（引脚 16）。
- **在固件中覆盖 SWD 引脚：** 在未加入延时的情况下将 PA13 或 PA14 重新配置为普通 GPIO 输出，会导致后续启动时锁死 SWD 编程器。要恢复，请在发起烧录命令时保持 `NRST` 为低电平（或将 `BOOT0` 拉高），即"复位下连接"（Connect Under Reset）。

## 备注

- **软件工具链：** 由 STM32CubeIDE、Keil MDK、PlatformIO 以及官方 `STM32duino` Arduino 内核原生支持。
