## 概述

**SHT31**（属于 Sensirion SHT3x 系列，包括 SHT30、SHT31 和 SHT35）是一款高精度数字湿度与温度传感器。它基于 Sensirion 的 CMOSens MEMS 技术，在单颗芯片上集成了电容式湿度传感器、带隙温度传感器、模数转换器和信号处理电路。

凭借出色的精度（$\pm 0.2^\circ\text{C}$ 温度精度、$\pm 2\%\text{ RH}$ 湿度精度）、低功耗、可清除内部凝露的板载加热元件、可编程阈值 ALERT 输出以及双 $I^2C$ 地址选项（`0x44` / `0x45`），SHT31 被广泛视为精密 HVAC 控制、气象站、实验室数据记录和工业 IoT 节点领域的黄金标准环境传感器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.15 V 至 5.5 V DC |
| **接口** | $I^2C$（最高 1 MHz Fast Mode Plus） |
| **默认 $I^2C$ 地址** | `0x44`（`ADDR` 引脚为低 / 未连接） |
| **备用 $I^2C$ 地址** | `0x45`（`ADDR` 引脚接高至 `VCC`） |
| **温度精度** | $\pm 0.2^\circ\text{C}$（$0^\circ\text{C}$ 至 $65^\circ\text{C}$ 典型值） |
| **湿度精度** | $\pm 2.0\%\text{ RH}$（$0\%$ 至 $100\%\text{ RH}$ 典型值） |
| **电流消耗** | $0.8\text{ mA}$ 工作 / $0.2\ \mu\text{A}$ 待机 |
| **特殊功能** | 板载内部加热器、硬件 ALERT 中断引脚 |

## 引脚定义

```pinout
module
```

转接模块提供 5-pin 或 6-pin 0.1"（2.54 mm）排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+2.15 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `ALR` / `ALERT` | 数字输出 | 可编程中断警报输出引脚（不用时保持开路） |
| 6 | `ADR` / `ADDR` | 数字输入 | $I^2C$ 地址选择（低 = `0x44`，高 = `0x45`） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.15 | 3.3 / 5.0 | 5.5 | V | DC |
| 工作电源电流 | $I_{CC}$ | — | 0.8 | 1.5 | mA | $I^2C$ 转换期间 |
| 待机电流 | $I_{sb}$ | — | 0.2 | 2.0 | µA | 空闲状态 |
| 加热器功耗 | $P_{heat}$ | — | 3.3 | 8.0 | mW | 3.3V 时启用内部加热器 |
| 温度精度（SHT31） | $T_{acc}$ | -0.2 | $\pm 0.2$ | +0.2 | °C | $0^\circ\text{C} \le T \le 65^\circ\text{C}$ |
| 湿度精度（SHT31） | $RH_{acc}$ | -2.0 | $\pm 2.0$ | +2.0 | % RH | $0\% \le RH \le 100\%$ |
| 测量持续时间 | $t_{meas}$ | 2.5 | 4.5 | 15.0 | ms | 低 / 中 / 高重复性 |

## $I^2C$ 命令与 CRC-8

SHT31 使用 16 位命令码（`MSB` 后跟 `LSB`）：

| 命令（16 位） | 说明 |
|---|---|
| `0x2C06` | 启用时钟延展，高重复性测量 |
| `0x2400` | 禁用时钟延展，高重复性测量 |
| `0x306D` | 软件复位（`SOFTRESET`） |
| `0x3070` | 启用加热器（`HEATER_ON`） |
| `0x3066` | 禁用加热器（`HEATER_OFF`） |
| `0xE000` | 读取状态寄存器 |

从传感器读取 6 个测量字节（2 字节 $RH$、1 字节 CRC、2 字节 Temp、1 字节 CRC）时，必须使用多项式 $X^8 + X^5 + X^4 + 1$（`0x31`，初值 `0xFF`）校验数据有效性。

### 换算公式

$$ \text{Temperature } (^\circ\text{C}) = -45 + 175 \times \left( \frac{S_T}{2^{16} - 1} \right) $$

$$ \text{Relative Humidity (\% RH)} = 100 \times \left( \frac{S_{RH}}{2^{16} - 1} \right) $$

## 接线

| SHT31 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 原生支持 2.15V–5.5V |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `ADDR` | | GND | GND | 接 GND 为 `0x44`，接 VCC 为 `0x45` |

## 示例

```cpp
#include <Wire.h>
#include "Adafruit_SHT31.h"

Adafruit_SHT31 sht31 = Adafruit_SHT31();

void setup() {
  Serial.begin(9600);
  while (!Serial) delay(10);

  Serial.println("Initializing SHT31 sensor...");
  // 默认地址 0x44
  if (!sht31.begin(0x44)) {
    Serial.println("Could not find SHT31! Check wiring.");
    while (1) delay(10);
  }
  Serial.println("SHT31 initialized.");
}

void loop() {
  float t = sht31.readTemperature();
  float h = sht31.readHumidity();

  if (!isnan(t) && !isnan(h)) {
    Serial.print("Temp: "); Serial.print(t); Serial.print(" °C | ");
    Serial.print("Humidity: "); Serial.print(h); Serial.println(" %RH");
  } else {
    Serial.println("Failed to read from SHT31");
  }

  delay(2000);
}
```

## 常见错误

- **让内部加热器持续运行：** 集成加热元件仅用于在高湿环境中烘干凝露。在正常测量期间让加热器保持开启会造成 $+3^\circ\text{C}$ 至 $+5^\circ\text{C}$ 的自热误差。
- **I2C 地址冲突：** 连接多个 SHT31 传感器时，若未将第二个单元的 `ADDR` 引脚拉高，就会在地址 `0x44` 上发生总线冲突。
- **忽略 CRC 字节：** 在噪声较大的 $I^2C$ 线路上忽略 CRC 校验，可能导致出现错误的尖峰读数。

## 备注

- **SHT30 与 SHT31 与 SHT35：** 三款器件的引脚定义和命令码完全相同。SHT30 是经济型（$\pm 3\% \text{ RH}$），SHT31 是标准级（$\pm 2\% \text{ RH}$），SHT35 是高精度级（$\pm 1.5\% \text{ RH}$）。
