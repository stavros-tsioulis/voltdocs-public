## 概述

**ST7789**（以及变体 ST7789V / ST7789VI）是 Sitronix 生产的 262,144 色图形 TFT-LCD 显示屏单芯片控制器/驱动器。它针对移动、可穿戴和智能家居 IoT 界面而设计，集成内部帧缓冲（$240 \times 320 \times 18\text{-bit}$ RAM），并通过支持高达 62.5 MHz 时钟速率的快速 4 线 SPI 总线驱动高密度 IPS 彩色显示面板。

流行的 breakout 模块配备方形 $240 \times 240$（1.3" / 1.54"）或长方形 $240 \times 320$（2.0" / 2.4"）IPS 屏幕，为 ESP32、Raspberry Pi 和 Arduino UI 应用提供鲜艳的色彩饱和度和宽广的可视角度。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带板载稳压器的模块） |
| **IC 逻辑电压（`VDD`）** | 2.4 V 至 3.3 V DC（标称 3.3 V） |
| **原生分辨率** | $240 \times 320$ 像素（模块通常裁剪为 $240 \times 240$） |
| **色彩深度** | 16 位 RGB565（65,536 色）或 18 位 RGB666 |
| **接口** | 4 线 SPI（SPI 模式 3 或模式 0） |
| **最大 SPI 时钟** | 最高 62.5 MHz（写入） |
| **背光控制** | 专用 `BLK` / `LED` 引脚（PWM 可调光） |

## 引脚

```pinout
module
```

常见的 7 引脚或 8 引脚 0.1"（2.54 mm）breakout 模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `GND` | 电源 | 地（0 V） |
| 2 | `VCC` | 电源 | 电源（+3.3 V 至 +5.0 V DC） |
| 3 | `SCL` / `SCK` | 数字输入 | SPI 串行时钟 |
| 4 | `SDA` / `MOSI` | 数字输入 | SPI 主机输出从机输入（数据输入） |
| 5 | `RES` / `RST` | 数字输入 | 低电平有效硬件复位 |
| 6 | `DC` / `RS` | 数字输入 | 数据 / 命令选择（低 = 命令，高 = 数据） |
| 7 | `CS` | 数字输入 | 低电平有效片选（部分 7 引脚模块上接低电平） |
| 8 | `BLK` / `LEDA` | 数字输入 | 背光使能 / PWM 亮度控制 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 3.3V LDO 的电源轨 |
| 逻辑输入高电平 | $V_{IH}$ | 0.7 $V_{DD}$ | 3.3 | 3.6 | V | `SCL`、`SDA`、`DC`、`CS`、`RES` |
| 逻辑输入低电平 | $V_{IL}$ | -0.3 | 0 | 0.3 $V_{DD}$ | V | `SCL`、`SDA`、`DC`、`CS`、`RES` |
| 逻辑驱动电流 | $I_{logic}$ | — | 8 | 15 | mA | 活动帧渲染 |
| 背光电流 | $I_{led}$ | — | 40 | 60 | mA | LED 亮度 100% |
| 最大 SPI 写入时钟 | $f_{SCK}$ | — | 30 | 62.5 | MHz | $V_{DD} = 3.3\text{ V}$ |
| 工作温度 | $T_{opr}$ | -30 | — | 85 | °C | 环境温度 |

## 寄存器映射

ST7789 通过 SPI 使用命令字节后跟数据载荷（命令时 `DC` 为低，数据时 `DC` 为高）：

| 命令 | 名称 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| `0x01` | `SWRESET` | 写 | — | 软件复位 |
| `0x11` | `SLPOUT` | 写 | — | 退出睡眠（退出低功耗睡眠） |
| `0x29` | `DISPON` | 写 | — | 显示开 |
| `0x2A` | `CASET` | 写 | — | 列地址设置（$X_{start}$ 至 $X_{end}$） |
| `0x2B` | `RASET` | 写 | — | 行地址设置（$Y_{start}$ 至 $Y_{end}$） |
| `0x2C` | `RAMWR` | 写 | — | 存储器写入（流式写入 RGB 像素数据） |
| `0x36` | `MADCTL` | 写 | `0x00` | 存储器数据访问控制（旋转、BGR/RGB） |
| `0x3A` | `COLMOD` | 写 | `0x66` | 接口像素格式（`0x55` = 16 位 RGB565） |

## 接线

| ST7789 引脚 | → | ESP32 | Arduino Uno（带电平转换器） | 备注 |
|---|---|---|---|---|
| `VCC` | | 3.3V / 5V | 5V | 板载 LDO 转换为 3.3V |
| `GND` | | GND | GND | 共地 |
| `SCL` | | GPIO 18（SCK） | D13 | 硬件 SPI 时钟 |
| `SDA` | | GPIO 23（MOSI） | D11 | 硬件 SPI 数据 |
| `RES` | | GPIO 4 | D8 | 硬件复位 |
| `DC` | | GPIO 2 | D9 | 数据 / 命令控制 |
| `CS` | | GPIO 5 | D10 | 片选（如存在） |
| `BLK` | | 3.3V | 5V | 拉高以获得 100% 背光 |

> [!WARNING]
> 逻辑电平兼容性：
> - ST7789 IC 严格工作在 **3.3 V 逻辑**。虽然部分 breakout 板为 `VCC` 配有 3.3V 稳压器，但许多更便宜的模块在 `SCL`、`SDA`、`DC` 和 `CS` 上**并未配备逻辑电平转换器**。
> - 将 Arduino Uno 的 5 V 逻辑直接连接到未加缓冲的 ST7789 模块会导致屏幕显示异常或 IC 永久损坏。请使用串联的 $1\text{ k}\Omega$ 电阻或 74LVC245 缓冲 IC。

## 示例

```cpp
#include <Adafruit_GFX.h>
#include <Adafruit_ST7789.h>
#include <SPI.h>

#define TFT_CS    5
#define TFT_RST   4
#define TFT_DC    2

Adafruit_ST7789 tft = Adafruit_ST7789(TFT_CS, TFT_DC, TFT_RST);

void setup() {
  Serial.begin(115200);
  
  // Initialize 240x240 ST7789 display
  tft.init(240, 240, SPI_MODE3);
  tft.setRotation(2);
  tft.fillScreen(ST77XX_BLACK);
  
  tft.setCursor(20, 100);
  tft.setTextColor(ST77XX_GREEN);
  tft.setTextSize(3);
  tft.println("VoltDocs");
}

void loop() {
  // Main execution loop
}
```

## 常见错误

- **缺少 $240 \times 240$ 偏移对齐：** 在 $240 \times 240$ 显示屏上，物理屏幕是从 ST7789 原生的 $240 \times 320$ RAM 阵列中裁剪而来的。设置错误的旋转偏移会导致显示边缘出现黑带或异常像素。请使用 `SPI_MODE3` 并设置正确的库偏移（`offset_x = 0, offset_y = 0` 或 `32`）。
- **颜色反转（RGB 与 BGR）：** ST7789 IPS 显示屏默认颜色可能反转。如果黑色显示为白色、蓝色显示为黄色，请在 setup 中调用 `tft.invertDisplay(true)`。
- **`BLK` 引脚悬空：** 在默认将 `BLK` 拉低的模块上，让背光引脚悬空会使屏幕变暗。

## 备注

- **ST7789 与 ST7735：** 与较旧的 ST7735 TN 显示屏相比，ST7789 提供更高的像素密度（$240 \times 240$ 对 $128 \times 160$）、更快的 SPI 填充率以及更出色的 IPS 可视角度。
