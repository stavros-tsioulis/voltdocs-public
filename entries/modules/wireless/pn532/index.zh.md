## 概述

**PN532** 是 NXP Semiconductors 制造的高度集成近场通信（NFC）与 13.56 MHz RFID 收发器 IC。它以 80C51 微控制器内核为核心，是创客项目中最通用的 NFC 控制器，支持**读写器模式**、**点对点（P2P）模式**和 **NFC 卡片模拟模式**。

与基础 RFID 读卡器（如仅能读取 ISO 14443A MIFARE 标签的 MFRC522）不同，PN532 可读写 **NTAG213 / NTAG215 / NTAG216** NFC 贴纸、MIFARE Classic/Ultralight 卡、FeliCa 卡，并能直接与支持 NFC 的智能手机（Android / Apple）通信。

## 快速参考

| | |
|---|---|
| **模块 VCC** | 3.3 V 至 5.0 V DC（板载 LDO） |
| **芯片 VDD / VBAT** | 2.7 V 至 5.5 V DC |
| **载波频率** | 13.56 MHz |
| **工作距离** | 最远 50 mm（5 cm） |
| **支持的协议** | ISO/IEC 14443A/B、MIFARE 1K/4K、NTAG、FeliCa、ISO/IEC 18092（NFCIP-1） |
| **工作模式** | 读写器、P2P（NFCIP-1）、卡片模拟（ISO 14443A） |
| **总线接口** | I2C（`0x24`）、SPI、HSU（高速 UART 115200 波特） |
| **接口选择** | 板载 2 位 DIP 开关（`SEL0`、`SEL1`） |

## 引脚图

```pinout
i2c-uart
```

```pinout
spi-control
```


### Elechouse 风格 V3 板连接器

该板分别提供 I²C/HSU 和 SPI/控制排针；上方已给出两幅引脚图。

| 排针 | 引脚 |
|---|---|
| I²C / HSU | `GND`、`VCC`、`SDA/TXD`、`SCL/RXD` |
| SPI / 控制 | `RSTO`、`IRQ`、`GND`、`VCC`、`SS`、`MOSI`、`MISO`、`SCK` |

`RSTO` 是复位**输出**，不得由主机驱动。请在上电前配置接口开关。

## 总线模式 DIP 开关配置

板载 2 位 DIP 开关（`SEL0`、`SEL1`）用于设定当前启用的硬件通信接口：

| 总线模式 | `SEL0` 开关位置 | `SEL1` 开关位置 | 使用的硬件协议 |
|---|---|---|---|
| **I2C 模式** | **ON（0）** | **OFF（1）** | I2C（地址 `0x24`，`SDA` 与 `SCL` 引脚） |
| **SPI 模式** | **OFF（1）** | **OFF（1）** | 4 线 SPI（`SS`、`SCK`、`MOSI`、`MISO`） |
| **HSU 模式** | **OFF（1）** | **ON（0）** | 高速 UART（`TX` 与 `RX`，115200 波特） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{BAT}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 活动发射电流 | $I_{TX}$ | — | 100 | 150 | mA | 射频场活动 |
| 掉电电流 | $I_{PD}$ | — | 1 | 5 | µA | 硬掉电 |
| 射频输出功率 | $P_{RF}$ | — | 100 | — | mW | 13.56 MHz 天线驱动 |
| 工作距离 | $d_{range}$ | 0 | 30 | 50 | mm | 取决于天线线圈尺寸 |

## 接线（I2C 模式示例）

| PN532 模块引脚 | → | 微控制器（Arduino Uno / ESP32） |
|---|---|---|
| `VCC` | | `5V`（或 `3.3V`） |
| `GND` | | `GND` |
| `SDA` | | `SDA`（Uno 上为 A4，ESP32 上为 GPIO21） |
| `SCL` | | `SCL`（Uno 上为 A5，ESP32 上为 GPIO22） |
| `IRQ` | | 带中断的 GPIO 引脚（例如 D2 / GPIO4） |

> [!NOTE]
> DIP 开关确认：
> 使用 I2C 模式时，请设置 DIP 开关 **`SEL0 = ON`**、**`SEL1 = OFF`**。更改 DIP 开关后需给 PN532 模块重新上电，新模式才会生效。

## 常见错误

- **更改 DIP 开关后未重新上电：** PN532 仅在**上电复位**时采样 `SEL0` 和 `SEL1` 引脚。通电状态下改变 DIP 开关位置不会切换总线模式。
- **忘记 I2C 上拉电阻：** 在裸自制 PCB 上使用 I2C 模式时，请在 `SDA` 和 `SCL` 上放置 $4.7\text{ k}\Omega$ 上拉电阻。
- **卡片模拟的限制：** 虽然 PN532 支持卡片模拟模式，但 iOS（Apple）和现代 Android 设备需要主机卡模拟（HCE）安全密钥。模拟专有门禁卡可能受智能手机操作系统安全层限制。

## 注释

- 兼容 Adafruit PN532 库、`NFCBridge` 和 ESPHome 的 `pn532` 组件。
