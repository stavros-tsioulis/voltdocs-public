## 概述

**ILI9341** 是 ILITEK（ILI Technology）生产的 a-Si TFT-LCD 驱动 IC。它可驱动 **240x320 像素（QVGA）** 分辨率的全彩显示屏，色彩深度达 262,144 色（18 位）或 65,536 色（16 位 RGB565）。

它被普遍用于 2.2 英寸、2.4 英寸、2.8 英寸和 3.2 英寸彩色显示 breakout 模块以及 Arduino Uno/Mega 显示扩展板（通常配带 XPT2046 电阻式触摸控制器和 SD 卡插槽）。

## 快速参考

| | |
|---|---|
| **模块 VCC** | 3.3 V 至 5.0 V DC（板载 LDO） |
| **芯片 VCI / VDDIO** | 2.3 V 至 3.3 V DC |
| **分辨率** | $240 \times 320$ 像素（QVGA） |
| **色彩深度** | 16 位 RGB565（65,536 色）或 18 位 RGB666（262,144 色） |
| **GRAM 缓冲** | $240 \times 320 \times 18\text{ bits}$（$172,800\text{ bytes}$ 帧缓冲） |
| **通信接口** | 4 线 SPI（写入时钟最高 10 MHz）、8 位 / 16 位并行 |
| **背光电流** | 3.3V 时约 80 mA（4 颗 LED 背光阵列） |

## 引脚

```pinout
module
```

### 标准 14 引脚红色 SPI TFT breakout 排针（含触摸与 SD 卡）

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `CS` | 数字输入 | LCD SPI 片选（低电平有效） |
| 4 | `RESET` | 数字输入 | LCD 低电平有效复位线 |
| 5 | `DC` / `RS` | 数字输入 | LCD 数据/命令控制（`LOW` = 命令，`HIGH` = 数据） |
| 6 | `SDI` / `MOSI` | 数字输入 | LCD SPI 主机输出从机输入 |
| 7 | `SCK` | 数字输入 | LCD SPI 串行时钟输入 |
| 8 | `LED` / `BL` | 电源 / PWM | 背光控制（+3.3 V DC 或 PWM 输入） |
| 9 | `SDO` / `MISO` | 数字输出 | LCD SPI 主机输入从机输出 |
| 10 | `T_CLK` | 数字输入 | 触摸控制器 SPI 时钟 |
| 11 | `T_CS` | 数字输入 | 触摸控制器 SPI 片选 |
| 12 | `T_DIN` | 数字输入 | 触摸控制器 SPI 数据输入（MOSI） |
| 13 | `T_DO` | 数字输出 | 触摸控制器 SPI 数据输出（MISO） |
| 14 | `T_IRQ` | 数字输出 | 触摸控制器中断输出（低电平有效） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | DC |
| 电源电压（芯片 VCI） | $V_{CI}$ | 2.5 | 2.8 | 3.3 | V | DC |
| 逻辑高电平输入 | $V_{IH}$ | $0.7 V_{IO}$ | — | $V_{IO}$ | V | SPI 控制线 |
| 逻辑低电平输入 | $V_{IL}$ | 0 | — | $0.3 V_{IO}$ | V | SPI 控制线 |
| 驱动器工作电流 | $I_{CC}$ | — | 15 | 20 | mA | 显示点亮 |
| 背光电流 | $I_{LED}$ | — | 80 | 100 | mA | $V_{LED} = 3.3\text{ V}$ |
| SPI 写入时钟周期 | $t_{SCWC}$ | 100 | — | — | ns | 写入时钟最高 10 MHz |

## 关键命令表

| 地址（十六进制） | 命令名 | 说明 |
|---|---|---|
| `0x01` | `SWRESET` | 软件复位命令 |
| `0x11` | `SLPOUT` | 退出睡眠（退出睡眠模式，启用 DC-DC 转换器） |
| `0x28` / `0x29` | `DISPOFF` / `DISPON` | 显示关 / 显示开 |
| `0x2A` | `CASET` | 列地址设置（$X_{start}$ 至 $X_{end}$，0 至 239） |
| `0x2B` | `PASET` | 页地址设置（$Y_{start}$ 至 $Y_{end}$，0 至 319） |
| `0x2C` | `RAMWR` | 存储器写入（流式写入 RGB565 16 位像素数据） |
| `0x36` | `MADCTL` | 存储器访问控制（方向：竖屏、横屏、翻转） |
| `0x3A` | `COLMOD` | 像素格式设置（`0x55` = 16 位 RGB565） |

## 接线

| ILI9341 模块引脚 | → | 微控制器（Arduino / ESP32） |
|---|---|---|
| `VCC` | | `5V`（或 `3.3V`） |
| `GND` | | `GND` |
| `CS` | | SPI `SS`（例如 Uno 的 D10 / ESP32 的 GPIO5） |
| `RESET` | | GPIO 引脚（例如 Uno 的 D8 / ESP32 的 GPIO4） |
| `DC` | | GPIO 引脚（例如 Uno 的 D9 / ESP32 的 GPIO2） |
| `SDI` / `MOSI` | | SPI `MOSI`（Uno 的 D11 / ESP32 的 GPIO23） |
| `SCK` | | SPI `SCK`（Uno 的 D13 / ESP32 的 GPIO18） |
| `LED` | | `3.3V`（或 PWM GPIO 引脚） |

> [!WARNING]
> 3.3V 逻辑电平警告：
> ILI9341 芯片输入严格为 **3.3V TTL 逻辑电平**。将 Arduino Uno 的 5V SPI 信号直接连接到 `CS`、`RESET`、`DC`、`MOSI` 和 `SCK` 会损坏控制器。请使用 CD4050 缓冲器或 $1\text{ k}\Omega / 2\text{ k}\Omega$ 电阻分压器。

## 常见错误

- **背光（`LED`）引脚悬空：** `LED` 背光引脚悬空会导致屏幕完全黑屏、不发光。请将 `LED` 连接到 3.3V。
- **软件 SPI 过慢 / 位操作：** 通过缓慢的软件 SPI 每帧整屏发送 $240 \times 320 \times 2\text{ bytes} = 153,600\text{ bytes}$ 会导致明显的画面撕裂和低帧率。请使用硬件 SPI DMA 外设（例如 ESP32 上的 `TFT_eSPI`）。
- **混淆 LCD SPI 与触摸 SPI：** LCD 显示屏（ILI9341）和触摸控制器（XPT2046）共用 MOSI、MISO 和 SCK 线，但需要**各自独立的片选（`CS` 与 `T_CS`）引脚**。

## 备注

- 高度优化的库包括 `TFT_eSPI`（ESP32 / RP2040）、`Adafruit_ILI9341` 以及 ESPHome 的 `ili9341` 平台组件。
