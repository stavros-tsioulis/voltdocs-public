## 概述

**ESP32-WROOM-32**（及变体 ESP32-WROOM-32D / 32E）是由 Espressif Systems 开发的旗舰级 Wi-Fi + 蓝牙 + 蓝牙 LE 微控制器模块。其核心是 **ESP32-D0WDQ6** 双核 32 位 Tensilica Xtensa LX6 微处理器，主频最高 240 MHz。

它面向物联网边缘设备、机器人、智能家居自动化（ESPHome、Home Assistant）、音频流和可穿戴电子设备，集成了 4 MB SPI 闪存、520 KB SRAM、加密硬件加速器，以及丰富的外设，包括电容触摸、ADC、DAC、I2S、SPI、I2C、UART 和 CAN 总线。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.0 V 至 3.6 V DC（标称 3.3 V） |
| **处理器** | 双核 32 位 Xtensa LX6（最高 240 MHz，600 DMIPS） |
| **内部 SRAM** | 520 KB SRAM（含 8 KB RTC FAST/SLOW 内存） |
| **外部 SPI 闪存** | 4 MB（可选最高 16 MB） |
| **Wi-Fi** | 802.11 b/g/n（最高 150 Mbps） |
| **蓝牙** | 蓝牙 v4.2 BR/EDR 和 BLE |
| **ADC / DAC** | 18 通道 12 位 SAR ADC，2 通道 8 位 DAC |
| **深度睡眠电流** | $5\text{ }\mu\text{A}$（RTC 定时器运行） |

## 引脚

```pinout
module
```

```pinout
devkit
```


### 标准 30 引脚 ESP32 DevKit 引出板引脚

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `EN` / `RST` | 数字输入 | 使能 / 复位引脚（高电平有效，拉高运行） |
| 2 | `VP` / `GPIO36` | 模拟输入 | ADC1_CH0 / RTC_GPIO0（仅输入） |
| 3 | `VN` / `GPIO39` | 模拟输入 | ADC1_CH3 / RTC_GPIO3（仅输入） |
| 4 | `GPIO34` | 模拟输入 | ADC1_CH6（仅输入，无内部上拉/下拉） |
| 5 | `GPIO35` | 模拟输入 | ADC1_CH7（仅输入，无内部上拉/下拉） |
| 6 | `GPIO32` | 触摸 / I/O | Touch9 / ADC1_CH4 / XTAL32 |
| 7 | `GPIO33` | 触摸 / I/O | Touch8 / ADC1_CH5 / XTAL32 |
| 8 | `GPIO25` | DAC / I/O | DAC1 / ADC2_CH8 / RTC_GPIO6 |
| 9 | `GPIO26` | DAC / I/O | DAC2 / ADC2_CH9 / RTC_GPIO7 |
| 10 | `GPIO27` | 触摸 / I/O | Touch7 / ADC2_CH17 |
| 11 | `GPIO14` | 触摸 / I/O | Touch6 / ADC2_CH16 / HSPI_CLK |
| 12 | `GPIO12` | 触摸 / I/O | Touch5 / ADC2_CH15 / HSPI_MISO（启动配置引脚！） |
| 13 | `GPIO13` | 触摸 / I/O | Touch4 / ADC2_CH14 / HSPI_MOSI |
| 14 | `GND` | 电源 | 地（0 V） |
| 15 | `VIN` / `5V` | 电源 | 5 V DC 电源输入（为板上 3.3V LDO 稳压器供电） |
| 16 | `GPIO23` | 数字 I/O | VSPI_MOSI |
| 17 | `GPIO22` | 数字 I/O | I2C `SCL` |
| 18 | `GPIO1` | 数字输出 | UART0 `TX` |
| 19 | `GPIO3` | 数字输入 | UART0 `RX` |
| 20 | `GPIO21` | 数字 I/O | I2C `SDA` |
| 21 | `GPIO19` | 数字 I/O | VSPI_MISO |
| 22 | `GPIO18` | 数字 I/O | VSPI_CLK |
| 23 | `GPIO5` | 数字 I/O | VSPI_CS（启动配置引脚！） |
| 24 | `GPIO17` | 数字 I/O | UART2 `TX` |
| 25 | `GPIO16` | 数字 I/O | UART2 `RX` |
| 26 | `GPIO4` | 触摸 / I/O | Touch0 / ADC2_CH0 |
| 27 | `GPIO2` | 触摸 / I/O | Touch2 / ADC2_CH2（烧录时必须悬空或为低电平） |
| 28 | `GPIO15` | 触摸 / I/O | Touch3 / ADC2_CH3 / HSPI_CS |
| 29 | `GND` | 电源 | 地（0 V） |
| 30 | `3V3` | 电源输出 | 稳压 +3.3 V DC 输出（或 3.3V 电源输入） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{DD}$ | 3.0 | 3.3 | 3.6 | V | DC |
| 峰值供电电流 | $I_{peak}$ | — | 240 | 500 | mA | 满功率 Wi-Fi 发射突发 |
| 调制解调器睡眠电流 | $I_{modem}$ | — | 20 | 30 | mA | CPU 240MHz 运行，射频空闲 |
| 轻度睡眠电流 | $I_{light}$ | — | 0.8 | 1.0 | mA | CPU 暂停，ULP / RTC 运行 |
| 深度睡眠电流 | $I_{deep}$ | — | 5 | 10 | µA | RTC 定时器运行 |
| 休眠电流 | $I_{hib}$ | — | 2.5 | 5 | µA | RTC 内存关闭 |
| 最大 GPIO 灌/拉电流 | $I_{GPIO}$ | — | 12 | 40 | mA | 每引脚最大值 |

## 启动配置引脚与引导配置

| 引脚 | 默认 | 功能 | 启动配置状态 |
|---|---|---|---|
| `GPIO0` | 上拉 | 启动模式 | `LOW` = ROM 串口烧录器，`HIGH` = SPI 闪存启动 |
| `GPIO2` | 下拉 | 启动模式 / LED | 串口烧录时必须为 `LOW` 或悬空 |
| `GPIO5` | 上拉 | SDIO 从机时序 | 启动时必须为 `HIGH` |
| `GPIO12` | 下拉 | 闪存电压（$V_{SPI}$） | `LOW` = 3.3V 闪存（默认），`HIGH` = 1.8V 闪存 |
| `GPIO15` | 上拉 | 静默启动日志 | `HIGH` = 在 TXD0 上以 115200 波特率输出调试日志 |

> [!WARNING]
> GPIO 限制与注意事项：
> - **仅输入引脚：** `GPIO34`、`GPIO35`、`GPIO36`（VP）和 `GPIO39`（VN）为**仅输入**。它们没有内部上拉或下拉电阻，不能用作输出。
> - **ADC2 与 Wi-Fi 冲突：** Wi-Fi 活动时不能使用 `ADC2` 通道（`GPIO0`、`2`、`4`、`12`–`15`、`25`–`27`）。使用 Wi-Fi 时请用 `ADC1`（`GPIO32`–`39`）进行模拟采样。
> - **GPIO12 1.8V LDO 陷阱：** 若上电时 `GPIO12` 被拉高，ESP32 会把内部闪存电压设为 1.8V，导致 3.3V SPI 闪存芯片失效，并使 ESP32 反复重启（`flash read err`）。

## 常见错误

- **烧录后仍将 GPIO0 拉低：** 如果 `GPIO0` 通过跳线接到 GND，ESP32 复位后会持续进入引导加载模式，而不运行应用程序代码。
- **从 3V3 引脚为外部大电流设备供电：** DevKit 板上的 3.3V LDO 最大输出约 500 mA。从 3V3 引脚为电机、舵机或大功率 LED 灯带供电会使稳压器过热。
- **Wi-Fi 发射时读取 ADC2：** 一旦调用 `WiFi.begin()`，在 ADC2 引脚上调用 `analogRead()` 会返回 `NaN` 或错误值。请始终将模拟传感器接到 `ADC1` 引脚。

## 备注

- 原生支持 FreeRTOS，并可使用 `xTaskCreatePinnedToCore()` 将任务绑定到指定核心。
