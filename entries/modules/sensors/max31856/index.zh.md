## 概述

**MAX31856** 是由 Maxim Integrated（Analog Devices）制造的先进 19 位冷端补偿热电偶转数字转换器 IC。它设计用于工业炉、窑炉、3D 打印机和环境试验箱中的高精度温度传感，原生支持八种标准热电偶类型（**K、J、N、R、S、T、E 和 B**）。

与较早的固定 K 型转换器（如 MAX6675 或 MAX31855）不同，MAX31856 具备针对非线性热电偶的**片上线性化查找表**、高精度 $19\text{-bit}$ 分辨率（每 LSB $0.0078125^\circ\text{C}$）、可编程 $50\text{ Hz} / 60\text{ Hz}$ 交流市电滤波抑制，以及双向 **SPI 接口（最高 5 MHz）**。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（扩展板包含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 3.0 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | SPI 模式 1 或模式 3（最高 5 MHz） |
| **支持的热电偶** | K、J、N、R、S、T、E、B（通过寄存器 `0x01` 配置） |
| **探头温度范围**| $-210^\circ\text{C}\text{ to }+1800^\circ\text{C}$（取决于热电偶类型） |
| **ADC 分辨率** | 19 位（每 LSB $0.0078125^\circ\text{C}$） |
| **冷端精度** | 在 $-40^\circ\text{C} \dots +125^\circ\text{C}$ 范围内为 $\pm 0.7^\circ\text{C}$ |
| **线噪声抑制** | 可编程 50 Hz 与 60 Hz 陷波滤波抑制 |
| **故障检测** | 开路、超温/欠温限值、对 GND/$V_{CC}$ 短路 |

## 引脚图（TSSOP-14 封装与扩展板排针）

```pinout module
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SDO` / `MISO`| 数字输出 | SPI 主机输入从机输出 |
| 4 | `SDI` / `MOSI`| 数字输入 | SPI 主机输出从机输入 |
| 5 | `CS` | 数字输入 | 低电平有效 SPI 片选 |
| 6 | `SCK` | 数字输入 | SPI 串行时钟 |
| 7 | `FLT` / `DRDY`| 数字输出 | 低电平有效故障或数据就绪中断引脚 |
| `+` / `-` | 螺钉端子 | 模拟输入 | 热电偶引线输入端子 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 1.2 | 2.0 | mA | 连续转换模式 |
| 冷端精度 | $T_{CJ\_acc}$| -0.7 | $\pm 0.7$ | +0.7 | °C | $-40^\circ\text{C} \dots +125^\circ\text{C}$ |
| 热电偶 ADC 位数 | $Res_{ADC}$| — | 19 | — | bits | 有符号 19 位输出 |
| LSB 温度步进 | $LSB_{temp}$| — | 0.0078125| — | °C | $1/128^\circ\text{C}$ |
| 转换时间（60Hz）| $t_{conv}$ | 143 | 170 | 185 | ms | 60Hz 滤波模式 |

## 寄存器配置与热电偶选择

- **CR0 寄存器（`0x00`）：** 自动转换模式（`0x80`）、50/60 Hz 噪声滤波（`0x01`）。
- **CR1 寄存器（`0x01`）：** 热电偶类型选择：
  - `0x00` = B 型
  - `0x01` = E 型
  - `0x02` = J 型
  - `0x03` = K 型（默认）
  - `0x04` = N 型
  - `0x05` = R 型
  - `0x06` = S 型
  - `0x07` = T 型

## 接线

| MAX31856 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `CS`  | | 数字 D10 | GPIO 5 | SPI 片选 |
| `SDI` (MOSI) | | 数字 D11 | GPIO 23 | SPI MOSI |
| `SDO` (MISO) | | 数字 D12 | GPIO 19 | SPI MISO |
| `SCK` (CLK)  | | 数字 D13 | GPIO 18 | SPI 时钟 |

## 示例（Adafruit_MAX31856 库）

```cpp
#include <Adafruit_MAX31856.h>

// 使用硬件 SPI，CS 接引脚 10
Adafruit_MAX31856 maxthermo = Adafruit_MAX31856(10);

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit MAX31856 Thermocouple Test");

  if (!maxthermo.begin()) {
    Serial.println("Could not initialize MAX31856 sensor! Check SPI wiring.");
    while (1);
  }

  // 将热电偶类型设为 K 型（可选：MAX31856_TCTYPE_K、J、N、R、S、T、E、B）
  maxthermo.setThermocoupleType(MAX31856_TCTYPE_K);
  Serial.println("MAX31856 Initialized for K-Type Thermocouple.");
}

void loop() {
  float temp = maxthermo.readThermocoupleTemperature();

  uint8_t fault = maxthermo.readFault();
  if (fault) {
    if (fault & MAX31856_FAULT_OPEN) Serial.println("Fault: Thermocouple Open!");
    if (fault & MAX31856_FAULT_OVUV) Serial.println("Fault: Over/Under Voltage!");
  } else {
    Serial.print("Probe Temp: "); Serial.print(temp); Serial.println(" °C");
  }

  delay(1000);
}
```

## 常见错误

- **让 `SDI`（MOSI）悬空：** 与只读的 MAX31855 不同，MAX31856 需要双向 SPI 接口来接收配置寄存器设置（如热电偶类型选择和 50Hz/60Hz 噪声滤波）。
- **软件中的热电偶类型选择与实际不符：** 使用 J 型探头时设置 `MAX31856_TCTYPE_K` 会引入超过 $\pm 20^\circ\text{C}$ 的非线性温度误差。

## 备注

- **MAX31856 与 MAX31855 对比：** MAX31856 支持 8 种热电偶类型，具备双向 SPI 控制和 $0.0078^\circ\text{C}$ 分辨率；MAX31855 仅支持 1 种热电偶类型（K 型）且为只读。
