## 概述

**HX8357**（具体为 HX8357-C 和 HX8357-D 变体）是 Himax Technologies 制造的单芯片 320x480 分辨率 65K/262K 色 TFT LCD 控制器/驱动器。它通常安装在 **3.5 英寸彩色 TFT 扩展板**、Adafruit FeatherWing 和 Raspberry Pi 显示 HAT 上，驱动完整的 $320 \times 480$ HVGA 图形显示。

HX8357 集成内部 **460.8 KB 图形 RAM（GRAM）**帧缓冲、数字伽马控制和时序发生器，支持高速 **4 线 SPI（最高 30 MHz）**和 **8 位 / 16 位 8080 并行总线接口**。它原生支持 Adafruit_GFX、TFT_eSPI 和 ESPHome。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 稳压器的扩展板模块） |
| **IC 电源电压（`VDD`）** | 2.4 V 至 3.3 V DC（标称 3.3 V） |
| **接口** | 4 线 SPI（最高 30 MHz）或 8 位 / 16 位 8080 并行 |
| **分辨率** | $320 \times 480$ 像素（HVGA 3.5" 显示格式） |
| **色深** | 16 位 RGB565（$65,536$ 色）/ 18 位（$262,144$ 色） |
| **板载 GRAM** | 460.8 KB 内部帧缓冲 |
| **背光控制** | PWM 可调光 LED 背光引脚（`LITE` / `LED`） |

## 引脚图（SPI 模式扩展板排针）

```pinout
module
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `CS` | 数字输入 | 低电平有效 SPI 片选 |
| 4 | `C/D` / `DC` | 数字输入 | 命令 / 数据选择引脚（低 = 命令，高 = 数据） |
| 5 | `RST` | 数字输入 | 低电平有效硬件复位引脚 |
| 6 | `MOSI` / `SDI`| 数字输入 | SPI 主机输出从机输入 |
| 7 | `SCK` / `CLK` | 数字输入 | SPI 串行时钟 |
| 8 | `MISO` / `SDO`| 数字输出 | SPI 主机输入从机输出（数据读取） |
| 9 | `LITE` / `LED` | 数字输入 | 背光阳极电源控制（PWM 可调光） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 逻辑 I/O 电压 | $V_{IO}$ | 1.65 | 3.3 | 3.3 | V | 3.3V 逻辑（5V 需电平转换器） |
| 逻辑电流（仅逻辑）| $I_{logic}$| — | 10 | 15 | mA | 活动显示绘制 |
| 背光 LED 电流 | $I_{led}$ | — | 100 | 150 | mA | 100% LED 背光亮度 |
| 最大 SPI 时钟频率 | $f_{SPI}$ | 0 | 24 | 30 | MHz | SPI 写操作 |
| 显示帧率 | $FPS$ | 30 | 60 | 90 | Hz | 可编程内部刷新 |

## 显示方向与颜色格式

- **RGB565 16 位颜色格式：** 5 位红、6 位绿、5 位蓝。
- **显示旋转模式：**
  - `0`：竖屏（$320 \times 480$，连接器在底部）。
  - `1`：横屏（$480 \times 320$，连接器在右侧）。
  - `2`：反向竖屏（$320 \times 480$，连接器在顶部）。
  - `3`：反向横屏（$480 \times 320$，连接器在左侧）。

## 接线（SPI 接口模式）

| HX8357 引脚 | → | Arduino Uno（经电平转换器） | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `CS`  | | 数字 D10 | GPIO 15 | SPI 片选 |
| `DC`  | | 数字 D9 | GPIO 2 | 命令/数据选择 |
| `RST` | | 数字 D8 | GPIO 4 | 硬件复位 |
| `MOSI`| | 数字 D11 | GPIO 23 | SPI MOSI |
| `SCK` | | 数字 D13 | GPIO 18 | SPI 时钟 |
| `LITE`| | 3.3V / 5V | GPIO 5 | PWM 背光调光 |

## 示例（Adafruit_HX8357 库）

```cpp
#include <SPI.h>
#include <Adafruit_GFX.h>
#include <Adafruit_HX8357.h>

#define TFT_CS   15
#define TFT_DC   2
#define TFT_RST  4

Adafruit_HX8357 tft = Adafruit_HX8357(TFT_CS, TFT_DC, TFT_RST);

void setup() {
  Serial.begin(115200);
  Serial.println("HX8357 320x480 TFT Display Test");

  tft.begin(HX8357D); // 初始化 HX8357D 变体
  tft.setRotation(1); // 横屏 480x320

  tft.fillScreen(HX8357_BLACK);
  tft.setTextColor(HX8357_WHITE);
  tft.setTextSize(3);
  tft.setCursor(20, 20);
  tft.println("VoltDocs TFT");

  tft.drawRect(20, 80, 440, 200, HX8357_BLUE);
  tft.fillCircle(240, 180, 50, HX8357_RED);
}

void loop() {
  // 主显示循环
}
```

## 常见错误

- **选错驱动子变体（HX8357-B 与 HX8357-D）：** HX8357-C 和 HX8357-D 的初始化命令序列寄存器与早期 HX8357-B 芯片不同。请确保软件中选择 `tft.begin(HX8357D)`。
- **无电平转换器直接接 5V 逻辑：** 虽然模块 `VIN` 可接受 5V，但 HX8357 逻辑信号（`CS`、`DC`、`MOSI`、`SCK`）最高为 3.3V 逻辑。

## 注释

- **HX8357 与 ILI9341 与 ILI9488：** HX8357 和 ILI9488 驱动 3.5" $320 \times 480$ 显示屏；ILI9341 驱动 2.2" 至 2.8" $240 \times 320$ 显示屏。
