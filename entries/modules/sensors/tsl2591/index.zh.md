## 概述

**TSL2591**（TSL25911FN）是由 ams OSRAM（原 TAOS）制造的超高动态范围数字环境光传感器（ALS）。作为广受欢迎的 TSL2561 的高级后继产品，它具备高达 **$600,000,000 : 1$ 的动态范围**，可测量从亚勒克斯级星光/月光（**$188\ \mu\text{Lux}$** 最小可检测信号）到全亮阳光（**88,000 Lux**）的光照水平。

TSL2591 集成两个积分式光电二极管：
- **通道 0（`CH0`）：** 全光谱二极管（同时检测可见光和红外光）。
- **通道 1（`CH1`）：** 红外二极管（仅检测红外光）。

通过在软件中计算两个通道之差，传感器可准确模拟人眼的明视觉响应曲线，同时还能通过 $I^2C$（`0x29`）独立测量红外光谱强度。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（转接模块含 3.3V LDO 稳压器） |
| **IC 供电电压（`VDD`）** | 2.7 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x29` |
| **动态范围** | 600,000,000 : 1 |
| **Lux 范围** | $188\ \mu\text{Lux}$（$0.000188\text{ Lux}$）至 88,000 Lux |
| **分辨率** | 16 位双通道数字计数输出（0 至 65,535 计数） |
| **可编程增益** | 低（$\times 1$）、中（$\times 25$）、高（$\times 428$）、最大（$\times 9876$） |
| **可编程积分时间**| 100 ms、200 ms、300 ms、400 ms、500 ms、600 ms |

## 引脚定义

```pinout
module
```

STEMMA QT / Qwiic 4-pin 连接器与 0.1" 排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` / `VCC` | 电源 | 供电输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `INT` | 数字输出 | 低电平有效中断输出（可编程 Lux 阈值） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 工作电源电流 | $I_{DD}$ | — | 250 | 350 | µA | 积分工作状态 |
| 关断电流 | $I_{sd}$ | — | 3.0 | 5.0 | µA | 软件关断模式 |
| 最小可检测 Lux | $Lux_{min}$| — | 0.000188 | — | Lux | 最大增益（$\times 9876$），$t_{int} = 600\text{ ms}$ |
| 最大可检测 Lux | $Lux_{max}$| — | 88000 | — | Lux | 低增益（$\times 1$），$t_{int} = 100\text{ ms}$ |
| 峰值灵敏度波长| $\lambda_p$| — | 630 (CH0) / 850 (CH1) | — | nm | 可见光与红外峰值 |

## 增益设置与积分时间表

| 增益设置 | 倍率符号 | 典型应用 |
|---|---|---|
| `TSL2591_GAIN_LOW` | $\times 1$ | 明亮的直射阳光（最高 88,000 Lux） |
| `TSL2591_GAIN_MED` | $\times 25$ | 标准室内照明 |
| `TSL2591_GAIN_HIGH` | $\times 428$ | 昏暗室内照明 / 阴天阴影 |
| `TSL2591_GAIN_MAX` | $\times 9876$ | 极暗环境 / 月光 / 星光 |

## Lux 计算数学

$$ \text{Lux} = \left( \frac{CH0 - CH1}{\text{Gain} \times \text{Integration Time (s)}} \right) \times C_{LUX\_DF} $$

其中 $C_{LUX\_DF} = 408.0$（TSL2591 的 Lux 器件因子常数）。

## 接线

| TSL2591 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 模块内含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_TSL2591 库）

```cpp
#include <Wire.h>
#include <Adafruit_Sensor.h>
#include "Adafruit_TSL2591.h"

Adafruit_TSL2591 tsl = Adafruit_TSL2591(2591); // 传入传感器 ID

void setup() {
  Serial.begin(9600);
  Serial.println("Adafruit TSL2591 Light Sensor Test");

  if (!tsl.begin()) {
    Serial.println("TSL2591 not found! Check wiring.");
    while (1);
  }
  
  // 配置增益和积分时间
  tsl.setGain(TSL2591_GAIN_MED);      // 25x 增益
  tsl.setTiming(TSL2591_INTEGRATIONTIME_100MS); // 100 ms 积分
}

void loop() {
  // 读取合并的 32 位通道数据（CH0 和 CH1）
  uint32_t lum = tsl.getFullLuminosity();
  uint16_t ir = lum >> 16;
  uint16_t full = lum & 0xFFFF;
  uint16_t visible = full - ir;

  float lux = tsl.calculateLux(full, ir);

  Serial.print("IR: "); Serial.print(ir);
  Serial.print(" | Full Spectrum: "); Serial.print(full);
  Serial.print(" | Visible: "); Serial.print(visible);
  Serial.print(" | Calculated Lux: "); Serial.println(lux);

  delay(1000);
}
```

## 常见错误

- **I2C 地址冲突：** TSL2591 的 $I^2C$ 地址是固定硬编码的（`0x29`）。
- **直射阳光下饱和：** 在全日照下使用中或高增益会导致 16 位寄存器饱和（上限 65,535 计数）。当全光谱读数达到 65,535 时，请将增益设置降低为 `TSL2591_GAIN_LOW`（$\times 1$）。

## 备注

- **TSL2591 与 TSL2561：** TSL2591 提供 $600,000,000 : 1$ 动态范围（TSL2561 为 $1,000,000 : 1$）、更高的最大 Lux（$88,000$ 对 $40,000$）以及更好的亚勒克斯灵敏度。
