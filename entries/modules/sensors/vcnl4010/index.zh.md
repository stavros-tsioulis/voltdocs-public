## 概述

**VCNL4010** 是 Vishay Intertechnology 制造的完全集成接近与环境光传感器（ALS）。它采用紧凑的 $3.95 \times 3.95\text{ mm}$ QFN 封装，在 $I^2C$ 总线（`0x13`）上集成内部 **$890\text{ nm}$ 红外（IR）发射 LED**、红外接近光电二极管、与人眼响应匹配的环境光光电二极管以及 16 位低噪声 Delta-Sigma ADC。

VCNL4010 设计用于检测 **$1\text{ mm}$ 至 $200\text{ mm}$** 范围内的物体反射和距离，具有可编程 IR LED 驱动电流（$10\text{ mA}$ 至 $200\text{ mA}$）和自动 $50\text{ Hz} / 60\text{ Hz}$ 环境光闪烁抑制。它广泛用于智能手机屏幕接近锁屏电路、机器人避障和智能无接触开关。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（扩展板含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 2.5 V 至 3.6 V DC（标称 3.3 V） |
| **IR LED 驱动电压（`IR_VCC`）**| 2.5 V 至 5.0 V DC |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x13` |
| **接近距离范围** | $1\text{ mm}$ 至 $200\text{ mm}$（$0.04\text{"}$ 至 $8\text{"}$） |
| **IR 发射波长** | 890 nm |
| **环境光范围** | 0.25 Lux 至 16,383 Lux（16 位计数输出） |
| **IR LED 驱动电流** | 10 mA 至 200 mA，以 10 mA 步进可编程 |
| **工作电流** | 活动 $1.5\text{ mA}$ / 待机 $1.5\ \mu\text{A}$ |

## 引脚图

```pinout
module
```

扩展板排针与 STEMMA QT / Qwiic 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `INT` | 数字输出 | 低电平有效中断输出（可编程接近阈值） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 1.5 | 3.0 | mA | 连续采样状态 |
| 待机电流 | $I_{sd}$ | — | 1.5 | 5.0 | µA | 软件待机模式 |
| IR 发射峰值波长| $\lambda_p$ | 870 | 890 | 910 | nm | IR LED 峰值发射 |
| IR LED 电流可编程| $I_{LED}$ | 10 | — | 200 | mA | 在寄存器 `0x83` 中配置 |
| 环境光分辨率| $Res_{ALS}$ | — | 0.25 | — | Lux/count | 16 位原始 ALS 计数 |

## 接近与环境光寄存器

- **命令寄存器（`0x80`）：** 使能接近（`0x08`）、使能环境光（`0x04`）或启动测量。
- **IR LED 电流寄存器（`0x83`）：** 配置 IR LED 驱动电流（$0\dots 20 \times 10\text{ mA}$）。
- **环境光数据（`0x85`–`0x86`）：** 16 位环境光计数（$0\dots 65535$）。
- **接近数据（`0x87`–`0x88`）：** 16 位接近计数（**计数越高表示物体越近**）。

## 接线

| VCNL4010 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 模块含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_VCNL4010 库）

```cpp
#include <Wire.h>
#include "Adafruit_VCNL4010.h"

Adafruit_VCNL4010 vcnl;

void setup() {
  Serial.begin(115200);
  while (!Serial) delay(10);

  Serial.println("Adafruit VCNL4010 Proximity & ALS Test");

  if (!vcnl.begin()) {
    Serial.println("VCNL4010 not found! Check I2C wiring.");
    while (1);
  }

  // 将 IR LED 电流设为 200 mA 以获得最大接近范围
  vcnl.setLEDcurrent(20); // 20 * 10mA = 200mA

  Serial.println("VCNL4010 initialized.");
}

void loop() {
  uint16_t ambient = vcnl.readAmbient();
  uint16_t proximity = vcnl.readProximity();

  Serial.print("Ambient Light: "); Serial.print(ambient);
  Serial.print(" | Proximity Count: "); Serial.println(proximity);

  delay(200);
}
```

## 常见错误

- **将接近原始计数当作毫米：** 接近输出是未校准的 16 位反射计数，不是直接以 mm 表示的距离。**计数越高表示物体越近**。
- **IR LED 电流设置过低：** 以 $10\text{ mA}$ 运行会把有效接近检测限制在 $<20\text{ mm}$。请调用 `setLEDcurrent(20)`（$200\text{ mA}$）以获得最大 $200\text{ mm}$ 检测范围。

## 注释

- **VCNL4010 与 APDS-9960 与 VL53L0X：** VCNL4010 使用红外强度反射；APDS-9960 增加手势识别；VL53L0X 使用飞行时间（ToF）激光脉冲实现毫米精度的绝对距离。
