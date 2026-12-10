## 概述

**Si7021** 是 Silicon Labs 制造的高精度 CMOS 相对湿度与温度传感器 IC。它采用 $3.0 \times 3.0\text{ mm}$ 6 引脚 DFN 封装（常在传感器开口处装配可选疏水 PTFE 保护膜滤罩），用于气象站、HVAC 环境控制和室内空气监测器。

Si7021 提供典型 **$\pm 3\%\ \text{RH}$** 和 **$\pm 0.4^\circ\text{C}$** 的精度、14 位温度 / 12 位湿度 ADC 分辨率、集成加热元件以及 $I^2C$ 输出（**`0x40`**），待机睡眠电流仅 **$60\text{ nA}$**。它与 HTU21D 完全命令兼容。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 稳压器的扩展板模块） |
| **IC 电源电压（`VDD`）** | 1.9 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$ 快速模式（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x40` |
| **湿度范围与精度**| $0\%\text{ to }100\%\text{ RH}$（典型 $\pm 3.0\%\ \text{RH}$） |
| **温度范围与精度**| $-40^\circ\text{C}\text{ to }+125^\circ\text{C}$（典型 $\pm 0.4^\circ\text{C}$） |
| **保护滤膜** | 可选出厂装配的 PTFE 疏水膜罩 |
| **待机电流** | $60\text{ nA}$（$0.06\ \mu\text{A}$） |

## 引脚图

```pinout module
```

扩展板模块 4 引脚排针：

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
| 活动电流 | $I_{CC}$ | — | 150 | 180 | µA | 活动湿度测量 |
| 待机电流 | $I_{sd}$ | — | 0.06 | 0.6 | µA | 睡眠模式 |
| 温度精度（$0^\circ\text{C}\dots 60^\circ\text{C}$）| $T_{acc}$ | -0.4 | $\pm 0.4$ | +0.4 | °C | 典型精度 |
| 湿度精度（$0\%\dots 80\%$）| $RH_{acc}$ | -3.0 | $\pm 3.0$ | +3.0 | % RH | 在 $25^\circ\text{C}$ |
| 转换时间（12 位湿度）| $t_{rh}$ | — | 10 | 12 | ms | 标准模式 |

## 数据计算与数学

- **温度计算（$^\circ\text{C}$）：**

$$ \text{Temperature } (^\circ\text{C}) = \left( \frac{175.72 \times \text{Raw 16-bit Temp Register}}{65536} \right) - 46.85 $$

- **湿度计算（$\%\text{ RH}$）：**

$$ \text{Relative Humidity } (\%\text{ RH}) = \left( \frac{125.0 \times \text{Raw 16-bit RH Register}}{65536} \right) - 6.0 $$

## 接线

| Si7021 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_Si7021 库）

```cpp
#include <Wire.h>
#include "Adafruit_Si7021.h"

Adafruit_Si7021 sensor = Adafruit_Si7021();

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit Si7021 Sensor Test");

  if (!sensor.begin()) {
    Serial.println("Couldn't find Si7021 sensor! Check I2C wiring.");
    while (1);
  }

  Serial.print("Found Si7021 Serial Number: 0x");
  Serial.println(sensor.readSerialNumber(), HEX);
}

void loop() {
  float temp = sensor.readTemperature();
  float humidity = sensor.readHumidity();

  Serial.print("Temperature: "); Serial.print(temp); Serial.print(" °C | ");
  Serial.print("Humidity: "); Serial.print(humidity); Serial.println(" % RH");

  delay(1000);
}
```

## 常见错误

- **撕掉白色 PTFE 滤膜保护贴：** 在传感器开口处装有白色 PTFE 膜罩的 Si7021 模块上，**不要试图撕掉白色膜**。它是可透气的疏水屏障，可保护电容式敏感元件免受灰尘污染，同时允许水蒸气通过。
- **地址冲突（`0x40`）：** Si7021 与 HTU21D、HDC1080 共用 $I^2C$ 地址 `0x40`。

## 注释

- **Si7021 与 HTU21D 与 SHT31：** Si7021 与 HTU21D 命令兼容，并包含可选出厂装配的保护性 PTFE 滤膜。
