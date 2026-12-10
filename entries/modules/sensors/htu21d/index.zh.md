## 概述

**HTU21D**（以及带 PTFE 滤膜的 HTU21DF 变体）是 TE Connectivity（原 Measurement Specialties）制造的数字相对湿度与温度传感器。它采用微型 $3.0 \times 3.0\text{ mm}$ 6 引脚 DFN 封装，广泛用于气象站、家庭自动化 HVAC 控制器和医疗设备。

HTU21D 提供典型 **$\pm 2\%\ \text{RH}$** 和 **$\pm 0.3^\circ\text{C}$** 的精度、用户可编程分辨率（12 位 RH / 14 位温度，最低 8 位 / 11 位）、CRC-8 校验、板载加热元件以及 $I^2C$ 接口（**`0x40`**），待机电流低至 **$0.14\ \mu\text{A}$**。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（扩展板含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 1.5 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$ 快速模式（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x40` |
| **湿度范围与精度**| $0\%\text{ to }100\%\text{ RH}$（典型 $\pm 2\%\ \text{RH}$） |
| **温度范围与精度**| $-40^\circ\text{C}\text{ to }+125^\circ\text{C}$（典型 $\pm 0.3^\circ\text{C}$） |
| **分辨率选项** | 12 位 RH / 14 位温度（默认）或 8 位 RH / 11 位温度 |
| **内部加热器** | 板载可编程加热器，用于传感器诊断与除雾 |
| **待机电流** | $VDD = 3.0\text{V}$ 时典型 $0.14\ \mu\text{A}$ |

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
| 活动电流 | $I_{CC}$ | — | 450 | 500 | µA | 活动转换状态 |
| 待机电流 | $I_{sd}$ | — | 0.14 | 0.5 | µA | 睡眠模式 |
| 湿度精度（$20\%\dots 80\%$）| $RH_{acc}$ | -2.0 | $\pm 2.0$ | +2.0 | % RH | 在 $25^\circ\text{C}$ |
| 温度精度（$0^\circ\text{C}\dots 60^\circ\text{C}$）| $T_{acc}$ | -0.3 | $\pm 0.3$ | +0.3 | °C | 在 $25^\circ\text{C}$ |
| 测量时间（14 位温度）| $t_{temp}$ | — | 44 | 50 | ms | 最大分辨率 |
| 测量时间（12 位湿度） | $t_{rh}$ | — | 14 | 16 | ms | 最大分辨率 |

## $I^2C$ 命令操作码与数学

- **触发温度测量（保持主机）：** `0xE3`
- **触发湿度测量（保持主机）：** `0xE5`
- **触发温度测量（非保持）：** `0xF3`
- **触发湿度测量（非保持）：** `0xF5`

### 温度计算（$^\circ\text{C}$）

$$ \text{Temperature } (^\circ\text{C}) = -46.85 + 175.72 \times \left( \frac{\text{Raw 16-bit Temp Register \& 0xFFFC}}{65536} \right) $$

### 湿度计算（$\%\text{ RH}$）

$$ \text{Relative Humidity } (\%\text{ RH}) = -6.0 + 125.0 \times \left( \frac{\text{Raw 16-bit RH Register \& 0xFFFC}}{65536} \right) $$

## 接线

| HTU21D 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_HTU21DF 库）

```cpp
#include <Wire.h>
#include "Adafruit_HTU21DF.h"

Adafruit_HTU21DF htu = Adafruit_HTU21DF();

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit HTU21D-F Humidity & Temp Test");

  if (!htu.begin()) {
    Serial.println("Couldn't find HTU21D-F sensor! Check I2C wiring.");
    while (1);
  }
}

void loop() {
  float temp = htu.readTemperature();
  float rel_hum = htu.readHumidity();

  Serial.print("Temp: "); Serial.print(temp); Serial.print(" °C | ");
  Serial.print("Humidity: "); Serial.print(rel_hum); Serial.println(" % RH");

  delay(1000);
}
```

## 常见错误

- **手指靠近敏感元件：** 人体皮肤会散发水分（$\ge 70\%\text{ RH}$）和热量。测量室内环境时请让手远离白色 PTFE 传感器滤膜。
- **忘记 I²C 总线地址冲突：** HTU21D 使用固定地址 `0x40`，若与 HDC1080 和 Si7021 放在同一 $I^2C$ 总线上会发生冲突。

## 注释

- **HTU21D 与 Si7021 与 SHT31：** HTU21D 与 Si7021 完全命令兼容；SHT31 精度更高（$\pm 1.5\%\text{ RH}$）且 I²C 地址可配置（`0x44`/`0x45`）。
