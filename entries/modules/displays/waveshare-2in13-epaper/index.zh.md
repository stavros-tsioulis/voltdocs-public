## 概述

**Waveshare 2.13 英寸电子纸显示 HAT** 是一款超低功耗电子墨水（E-Ink）显示模块，分辨率为 **$250 \times 122$ 像素**。它以板载控制器（V4 版本为 SSD1680）为核心，通过 3 线或 4 线 SPI 总线连接微控制器和单板计算机。

电子纸显示屏像实体纸张一样反射环境光，消除了背光眩光，同时在直射阳光下仍保持完全可读性。关键在于，电泳式 E-Ink 显示屏**维持静态图像时零功耗**——只有在屏幕更新时才会耗电。它支持快速**局部刷新（0.3 秒）**且无屏幕闪烁，广泛应用于 Raspberry Pi 桌面仪表盘、加密货币行情显示器、气象站和电池供电的 Home Assistant 传感器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（板载电平转换器） |
| **显示区域** | 2.13 英寸对角线（$48.55\text{ mm} \times 23.71\text{ mm}$） |
| **分辨率** | $250 \times 122$ 像素（130 DPI） |
| **显示颜色** | 黑白（单色） |
| **接口** | 3 线 / 4 线 SPI |
| **全刷新耗时** | 约 2.0 秒 |
| **局部刷新耗时** | 约 0.3 秒 |
| **待机功耗** | $<0.017\text{ mW}$（空闲时电流接近零） |
| **外形规格** | Raspberry Pi 40 引脚 GPIO HAT footprint + 8 引脚 JST 连接器 |

## 引脚（8 引脚 JST 连接器与 Raspberry Pi 40 引脚排针）

```pinout
module
```

| 引脚 | 线缆颜色 | 名称 | 类型 | Pi GPIO 排针引脚 | 说明 |
|---|---|---|---|---|---|
| 1 | 红色 | `VCC` | 电源 | Pin 2（5V）/ Pin 1（3.3V） | 电源（+3.3 V 至 +5.0 V DC） |
| 2 | 黑色 | `GND` | 电源 | Pin 6（GND） | 接地参考（0 V） |
| 3 | 蓝色 | `DIN` / `MOSI`| 数字输入 | Pin 19（GPIO 10 - SPI0_MOSI）| SPI 主机输出数据 |
| 4 | 黄色 | `CLK` / `SCK` | 数字输入 | Pin 23（GPIO 11 - SPI0_SCLK）| SPI 串行时钟 |
| 5 | 橙色 | `CS` | 数字输入 | Pin 24（GPIO 8 - SPI0_CE0） | 低电平有效 SPI 片选 |
| 6 | 绿色 | `DC` | 数字输入 | Pin 22（GPIO 25） | 数据 / 命令选择（低 = 命令，高 = 数据） |
| 7 | 白色 | `RST` | 数字输入 | Pin 11（GPIO 17） | 低电平有效复位引脚 |
| 8 | 紫色 | `BUSY` | 数字输出 | Pin 18（GPIO 24） | 高电平有效忙信号（高 = 屏幕正在刷新） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | DC |
| 活动刷新功率 | $P_{refresh}$| — | 26.4 | 40.0 | mW | 屏幕更新期间 |
| 待机休眠功率 | $P_{sleep}$ | — | 0.017 | 0.03 | mW | 深度睡眠模式 |
| 全刷新时间 | $t_{full}$ | — | 2.0 | 3.0 | s | 室温（$25^\circ\text{C}$） |
| 局部刷新时间 | $t_{part}$ | — | 0.3 | 0.5 | s | 室温（$25^\circ\text{C}$） |
| 可视角度 | $\theta$ | $>170^\circ$ | — | — | deg | 全反射角度 |
| 工作温度 | $T_{opr}$ | 0 | 25 | 50 | °C | 黑白单色版本 |

## 刷新模式与屏幕维护

1. **全刷新：** 整屏反相（黑至白闪烁）以清除残影。必须至少每 24 小时执行一次，以防止 E-Ink 永久灼伤。
2. **局部刷新：** 仅更新变化的像素区域（例如时钟数字），约 0.3 秒完成，不进行全屏闪烁。
3. **深度睡眠命令（`0x10`）：** 更新显示后，发出深度睡眠命令以关闭内部电荷泵，防止直流电压损坏电泳面板。

## 接线（Arduino / ESP32 SPI 连接）

| 电子纸引脚 | → | ESP32 GPIO | Arduino Uno | 备注 |
|---|---|---|---|---|
| `VCC` | | 3.3V | 5V / 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `DIN`（MOSI） | | GPIO 23 | 数字 D11 | SPI 数据 |
| `CLK`（SCK）  | | GPIO 18 | 数字 D13 | SPI 时钟 |
| `CS`  | | GPIO 5 | 数字 D10 | SPI 片选 |
| `DC`  | | GPIO 17 | 数字 D9 | 数据/命令引脚 |
| `RST` | | GPIO 16 | 数字 D8 | 硬件复位 |
| `BUSY`| | GPIO 4 | 数字 D7 | 忙状态输出 |

## 示例（Raspberry Pi Python `waveshare_epd`）

```python
import sys
import os
import time
from waveshare_epd import epd2in13_V4
from PIL import Image, ImageDraw, ImageFont

epd = epd2in13_V4.EPD()

print("Initializing 2.13inch e-Paper...")
epd.init()
epd.Clear()

# Create blank image canvas for drawing (250x122)
image = Image.new('1', (epd.height, epd.width), 255)  # 255: clear/white background
draw = ImageDraw.Draw(image)

font = ImageFont.load_default()
draw.text((10, 20), 'VoltDocs E-Ink Dashboard', font=font, fill=0)
draw.text((10, 50), 'Temp: 22.4 C | RH: 45%', font=font, fill=0)
draw.line([(10, 40), (200, 40)], fill=0, width=2)

# Display rendered image on screen
epd.display(epd.getbuffer(image))
time.sleep(2)

print("Entering Deep Sleep mode to save power...")
epd.sleep()
```

## 常见错误

- **让显示屏持续通电而不发出 `sleep()`：** 在不使控制器进入睡眠的情况下持续向 E-Ink 面板施加电压，会随着时间造成永久残影和面板劣化。
- **忽略 `BUSY` 线：** 在 `BUSY` 引脚为高时发送 SPI 命令会破坏显示存储器。在发出新的刷新命令前，请始终等待 `BUSY` 变为低电平。

## 备注

- **2.13" 电子纸变体：** Waveshare 生产多个 2.13" 版本：V2（SSD1675）、V3、V4（SSD1680）以及三色（黑/白/红或黑/白/黄）。请确保软件驱动与您的具体版本匹配。
