## 概述

**HDC1080** 是 Texas Instruments 制造的低功耗、高精度数字相对湿度与温度传感器。它采用超紧凑的 $3.0 \times 3.0\text{ mm}$ 6 引脚 WSON 封装，可测量 **$0\%\text{ to }100\%\text{ RH}$** 的相对湿度和 **$-40^\circ\text{C}\text{ to }+125^\circ\text{C}$** 的环境温度。

HDC1080 提供典型 **$\pm 2\%\ \text{RH}$** 和 **$\pm 0.2^\circ\text{C}$** 的精度、14 位 ADC 分辨率、集成加热元件（用于除凝露）以及 $I^2C$ 接口（`0x40`），1 Hz 采样时平均仅消耗 **$1.3\ \mu\text{A}$**（睡眠模式 $700\text{ nA}$）。它非常适合电池供电的环境监测、智能温控器和气象站。

## 快速参考

| | |
|---|---|
| **工作电压（`VDD`）** | 2.7 V 至 5.5 V DC（标称 3.3 V 或 5.0 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x40` |
| **湿度范围与精度**| $0\%\text{ to }100\%\text{ RH}$（典型 $\pm 2\%\ \text{RH}$） |
| **温度范围与精度**| $-40^\circ\text{C}\text{ to }+125^\circ\text{C}$（典型 $\pm 0.2^\circ\text{C}$） |
| **ADC 分辨率** | 14 位（可在寄存器 `0x02` 中配置为 11 位或 8 位） |
| **内部加热器** | 软件控制的集成加热元件，用于除雾 |
| **平均功耗** | 每秒 1 次采样时 $1.3\ \mu\text{A}$ / 睡眠 $700\text{ nA}$ |

## 引脚图

```pinout
module
```

扩展板模块 4 引脚排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+2.7 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 活动转换电流| $I_{active}$| — | 210 | 300 | µA | 活动采样 |
| 睡眠电流 | $I_{sleep}$ | — | 0.7 | 1.1 | µA | 睡眠状态 |
| 温度精度（$20^\circ\text{C}\dots 60^\circ\text{C}$）| $T_{acc}$ | -0.2 | $\pm 0.2$ | +0.2 | °C | 典型精度 |
| 湿度精度（$20\%\dots 80\%$）| $RH_{acc}$ | -2.0 | $\pm 2.0$ | +2.0 | % RH | $25^\circ\text{C}$ 时典型精度 |
| 转换时间（14 位）| $t_{conv}$ | — | 6.5（T）/ 6.5（RH） | — | ms | 双测量 |

## 数据计算与数学

- **温度寄存器（`0x00`）：**

$$ \text{Temperature } (^\circ\text{C}) = \left( \frac{\text{Raw 16-bit Temp Register}}{65536} \right) \times 165.0 - 40.0 $$

- **湿度寄存器（`0x01`）：**

$$ \text{Relative Humidity } (\%\text{ RH}) = \left( \frac{\text{Raw 16-bit RH Register}}{65536} \right) \times 100.0\% $$

## 接线

| HDC1080 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（ClosedCube_HDC1080 库）

```cpp
#include <Wire.h>
#include "ClosedCube_HDC1080.h"

ClosedCube_HDC1080 hdc1080;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("TI HDC1080 Temp & Humidity Sensor Test");
  
  // 默认 I2C 地址 0x40
  hdc1080.begin(0x40);

  Serial.print("Device Manufacturer ID: 0x");
  Serial.println(hdc1080.readManufacturerId(), HEX);
}

void loop() {
  float temp = hdc1080.readTemperature();
  float humidity = hdc1080.readHumidity();

  Serial.print("Temperature: "); Serial.print(temp); Serial.print(" °C | ");
  Serial.print("Humidity: "); Serial.print(humidity); Serial.println(" % RH");

  delay(2000);
}
```

## 常见错误

- **忘记 I²C 总线地址：** HDC1080 具有固定硬编码的 $I^2C$ 地址（`0x40`）。与其他固定 `0x40` 器件（如 HTU21D 或 INA219）共用总线会导致 $I^2C$ 总线冲突。
- **板载加热器导致自热：** HDC1080 包含内部加热元件（配置寄存器 `0x02` 的位 13）。正常环境检测时应保持加热器**关闭**，以避免 $+5^\circ\text{C}\dots +10^\circ\text{C}$ 的温度测量误差。仅在需要蒸发凝结水时短暂使能加热器。

## 注释

- **HDC1080 与 HDC2080 与 HTU21D：** HDC1080 通过 $I^2C$ 提供 $\pm 2\%\ \text{RH}$ 精度；HDC2080 是更新的超低功耗版本（睡眠 $50\text{ nA}$）；HTU21D 是 TE Connectivity 的等效传感器。
