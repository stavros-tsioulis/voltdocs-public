## 概述

**SHT40** 是 Sensirion 第四代业界领先的数字相对湿度与温度传感器。它采用微型 $1.5 \times 1.5\text{ mm}$ 4 引脚 DFN 封装，提供同类最佳的 **$\pm 1.8\%\ \text{RH}$** 湿度精度和 **$\pm 0.2^\circ\text{C}$** 温度精度。

SHT40 可在 **$1.08\text{V}$ 至 $3.6\text{V}$ DC** 的扩展电源范围内工作，空闲电流仅 **$80\text{ nA}$**，具有集成可变功率内部加热器（最大 $200\text{ mW}$）用于自净化和除凝露、16 位 ADC 输出以及 $I^2C$ 接口（默认 **`0x44`**）。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 稳压器的扩展板模块） |
| **IC 电源电压（`VDD`）** | 1.08 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$ 快速模式增强版（最高 1.0 MHz） |
| **默认 $I^2C$ 地址** | `0x44`（SHT40-AD1B）/ `0x45`（SHT40-BD1B） |
| **湿度范围与精度**| $0\%\text{ to }100\%\text{ RH}$（典型 $\pm 1.8\%\ \text{RH}$） |
| **温度范围与精度**| $-40^\circ\text{C}\text{ to }+125^\circ\text{C}$（典型 $\pm 0.2^\circ\text{C}$） |
| **可变功率加热器** | 3 个功率档（$20\text{ mW}, 110\text{ mW}, 200\text{ mW}$）用于除凝露 |
| **空闲电源电流** | $80\text{ nA}$（$0.08\ \mu\text{A}$） |

## 引脚图

```pinout module
```

扩展板排针与 STEMMA QT / Qwiic 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 平均电流（1 Hz 采样）| $I_{avg}$ | — | 0.4 | 1.0 | µA | 低重复性模式 |
| 空闲电流 | $I_{idle}$| — | 80 | 150 | nA | 睡眠模式 |
| 温度精度（$15^\circ\text{C}\dots 40^\circ\text{C}$）| $T_{acc}$ | -0.2 | $\pm 0.2$ | +0.2 | °C | 高精度模式 |
| 湿度精度（$20\%\dots 80\%$）| $RH_{acc}$ | -1.8 | $\pm 1.8$ | +1.8 | % RH | 在 $25^\circ\text{C}$ |
| 高精度测量时间| $t_{meas}$ | — | 6.9 | 8.3 | ms | 16 位测量 |

## $I^2C$ 命令与换算公式

- **测量高精度：** `0xFD`（6.9 ms 转换）。
- **测量中精度：** `0xF6`（4.5 ms 转换）。
- **测量低精度：** `0xE0`（1.7 ms 转换）。
- **激活加热器（$200\text{ mW}$，1 秒）：** `0x39`

### 温度计算（$^\circ\text{C}$）

$$ \text{Temperature } (^\circ\text{C}) = -45.0 + 175.0 \times \left( \frac{\text{Raw 16-bit Temp Register}}{65535} \right) $$

### 相对湿度计算（$\%\text{ RH}$）

$$ \text{Relative Humidity } (\%\text{ RH}) = -6.0 + 125.0 \times \left( \frac{\text{Raw 16-bit RH Register}}{65535} \right) $$

*（将 RH 输出限幅至 $0\%\dots 100\%\text{ RH}$）。*

## 接线

| SHT40 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_SHT4x 库）

```cpp
#include <Wire.h>
#include "Adafruit_SHT4x.h"

Adafruit_SHT4x sht4 = Adafruit_SHT4x();

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit SHT40 Humidity & Temp Test");

  if (!sht4.begin()) {
    Serial.println("Couldn't find SHT40 sensor! Check I2C wiring.");
    while (1);
  }

  sht4.setPrecision(SHT4X_HIGH_PRECISION);
  sht4.setHeater(SHT4X_NO_HEATER);
}

void loop() {
  sensors_event_t humidity, temp;
  sht4.getEvent(&humidity, &temp);

  Serial.print("Temperature: "); Serial.print(temp.temperature); Serial.print(" °C | ");
  Serial.print("Humidity: "); Serial.print(humidity.relative_humidity); Serial.println(" % RH");

  delay(1000);
}
```

## 常见错误

- **让内部加热器持续运行：** 持续运行 $200\text{ mW}$ 加热器会造成严重的传感器自热（$+15^\circ\text{C}\dots +30^\circ\text{C}$ 温度偏置）。请仅在短促的 1 秒区间内使用加热脉冲。
- **将换算公式与 SHT31/SHT21 混淆：** SHT40 使用更新的温度公式偏移（$-45.0 + 175.0 \times \dots$），与 SHT31（$-45.0 + 175.0$）和 SHT21（$-46.85 + 175.72$）不同。

## 注释

- **Sensirion SHT40 系列：** SHT40（$\pm 1.8\%\ \text{RH}$ 标准级）、SHT41（$\pm 1.5\%\ \text{RH}$ 高精度）、SHT45（$\pm 1.0\%\ \text{RH}$ 超高精度）。
