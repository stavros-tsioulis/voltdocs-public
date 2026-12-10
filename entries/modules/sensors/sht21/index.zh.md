## 概述

**SHT21** 是 Sensirion 制造的高精度数字相对湿度与温度传感器。它基于 Sensirion 专有的 **CMOSens 技术**，在紧凑的 $3.0 \times 3.0\text{ mm}$ 6 引脚 DFN 封装内集成电容式湿度敏感元件、带隙温度传感器和 14 位 ADC。

SHT21 提供典型 **$\pm 2\%\ \text{RH}$** 和 **$\pm 0.3^\circ\text{C}$** 的精度、用户可配置分辨率（12 位 RH / 14 位温度，最低 8 位 / 11 位）、CRC-8 校验、内部加热元件以及 $I^2C$ 接口（**`0x40`**），待机电流仅 **$0.15\ \mu\text{A}$**。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 稳压器的扩展板） |
| **IC 电源电压（`VDD`）** | 2.1 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$ 快速模式（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x40` |
| **湿度范围与精度**| $0\%\text{ to }100\%\text{ RH}$（典型 $\pm 2\%\ \text{RH}$） |
| **温度范围与精度**| $-40^\circ\text{C}\text{ to }+125^\circ\text{C}$（典型 $\pm 0.3^\circ\text{C}$） |
| **分辨率选项** | 12 位 RH / 14 位温度（默认）或 8 位 RH / 11 位温度 |
| **内部加热器** | 板载可编程加热器，用于诊断测试 |
| **待机电流** | $VDD = 3.0\text{V}$ 时典型 $0.15\ \mu\text{A}$ |

## 引脚图

```pinout module
```

扩展板模块 4 引脚排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 4 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动测量电流| $I_{CC}$ | — | 150 | 330 | µA | 活动采样 |
| 睡眠电流 | $I_{sd}$ | — | 0.15 | 0.4 | µA | 睡眠模式 |
| 温度精度（$0^\circ\text{C}\dots 60^\circ\text{C}$）| $T_{acc}$ | -0.3 | $\pm 0.3$ | +0.3 | °C | 在 $25^\circ\text{C}$ |
| 湿度精度（$20\%\dots 80\%$）| $RH_{acc}$ | -2.0 | $\pm 2.0$ | +2.0 | % RH | 在 $25^\circ\text{C}$ |
| 测量时间（14 位温度）| $t_{temp}$ | — | 66 | 85 | ms | 最大分辨率 |
| 测量时间（12 位湿度） | $t_{rh}$ | — | 22 | 29 | ms | 最大分辨率 |

## $I^2C$ 命令操作码与数学

- **保持主机模式温度：** `0xE3`
- **保持主机模式湿度：** `0xE5`
- **非保持主机模式温度：** `0xF3`
- **非保持主机模式湿度：** `0xF5`

### 温度计算（$^\circ\text{C}$）

$$ \text{Temperature } (^\circ\text{C}) = -46.85 + 175.72 \times \left( \frac{\text{Raw 16-bit Temp Register \& 0xFFFC}}{65536} \right) $$

### 相对湿度计算（$\%\text{ RH}$）

$$ \text{Relative Humidity } (\%\text{ RH}) = -6.0 + 125.0 \times \left( \frac{\text{Raw 16-bit RH Register \& 0xFFFC}}{65536} \right) $$

## 接线

| SHT21 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（SHT21 Arduino 库）

```cpp
#include <Wire.h>
#include "SHT21.h"

SHT21 sht;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("Sensirion SHT21 Sensor Test");
  sht.begin();
}

void loop() {
  float temp = sht.getTemperature();
  float humidity = sht.getHumidity();

  Serial.print("Temperature: "); Serial.print(temp); Serial.print(" °C | ");
  Serial.print("Humidity: "); Serial.print(humidity); Serial.println(" % RH");

  delay(1000);
}
```

## 常见错误

- **I²C 线路未上拉：** SHT21 要求在 `SDA` 和 `SCL` 上加 $4.7\text{ k}\Omega$ 上拉电阻。
- **忘记 I²C 地址 `0x40` 冲突：** SHT21 与 HTU21D、HDC1080 共用固定地址 `0x40`。

## 注释

- **Sensirion SHT 系列演进：** SHT11（类 1-Wire 协议）$\rightarrow$ **SHT21（$I^2C$ 0x40）** $\rightarrow$ SHT31（$I^2C$ 0x44/0x45）$\rightarrow$ SHT40（$I^2C$ 0x44 超低功耗）。
