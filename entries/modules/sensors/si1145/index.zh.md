## 概述

**SI1145** 是 Silicon Labs 制造的多波段环境光、紫外线指数和接近传感器。它用于气象站监测器、户外太阳能跟踪器和智能可穿戴设备，可提供经校准的**太阳紫外线指数读数（$0\dots 11+$）**，而无需昂贵的真紫外滤光片。

SI1145 并不直接测量微弱的紫外光子，而是根据集成**可见光与红外（IR）光电二极管**的同时测量结果，使用内部算法公式计算紫外线指数。它还支持 3 路 LED 驱动通道，可在 $I^2C$ 总线（**`0x60`**）上实现多轴接近检测（$0\text{ to }50\text{ cm}$）。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 稳压器的扩展板模块） |
| **IC 电源电压（`VDD`）** | 1.71 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x60` |
| **测量光谱** | 可见光、红外（$850\text{ nm}$）以及算法太阳紫外线指数 |
| **紫外线指数范围** | 0 至 11+（经校准的紫外线指数等级） |
| **接近检测范围** | $0\text{ to }50\text{ cm}$（配合外部红外 LED 驱动器） |
| **待机电流** | $500\text{ nA}$（$0.5\ \mu\text{A}$） |

## 引脚图

```pinout module
```

扩展板模块 6 引脚排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `INT` | 数字输出 | 低电平有效中断输出引脚 |
| 6 | `LED` | 输出 | 可编程红外 LED 灌电流驱动器输出 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 500 | 800 | µA | 活动采样 |
| 待机电流 | $I_{sd}$ | — | 0.5 | 2.0 | µA | 睡眠状态 |
| 紫外线指数分辨率 | $Res_{UV}$ | — | 0.01 | — | UV Index | 计算的紫外线指数输出 |
| 可见光光电二极管峰值 | $\lambda_{vis}$| — | 540 | — | nm | 可见光峰值 |
| 红外光电二极管峰值 | $\lambda_{IR}$ | — | 850 | — | nm | 红外光峰值 |

## 紫外线指数计算

SI1145 返回 `Visible`、`IR` 和 `UV Index` 的原始 16 位整数：

$$ \text{Solar UV Index} = \frac{\text{Raw 16-Bit UV Register Value}}{100.0} $$

*（示例：原始 UV 寄存器读数为 `250` 对应太阳紫外线指数 **2.5**）。*

## 接线

| SI1145 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_SI1145 库）

```cpp
#include <Wire.h>
#include "Adafruit_SI1145.h"

Adafruit_SI1145 uv = Adafruit_SI1145();

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit SI1145 Light & UV Sensor Test");

  if (!uv.begin()) {
    Serial.println("Could not find SI1145 sensor! Check I2C wiring.");
    while (1);
  }

  Serial.println("SI1145 Initialized.");
}

void loop() {
  float visible = uv.readVisible();
  float ir = uv.readIR();
  float uvIndex = uv.readUV() / 100.0;

  Serial.print("Visible: "); Serial.print(visible);
  Serial.print(" | IR: "); Serial.print(ir);
  Serial.print(" | UV Index: "); Serial.println(uvIndex);

  delay(1000);
}
```

## 常见错误

- **在室内 LED/荧光灯下测试：** 室内人工光源几乎不发出紫外线辐射。算法紫外线指数会返回 `0.0`。请在户外直射阳光下测试。
- **忘记将原始 UV 整数除以 100：** `readUV()` 寄存器返回的是乘以 100 的整数计数。请始终除以 `100.0` 以获得标准紫外线指数值。

## 注释

- **SI1145 与 VEML6070 与 LTR390：** SI1145 通过红外/可见光光电二极管算法计算紫外线指数；VEML6070 直接测量 UVA；LTR390 直接测量紫外和照度。
