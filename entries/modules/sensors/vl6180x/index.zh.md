## 概述

**VL6180X** 是 STMicroelectronics 第一代 FlightSense 三合一智能光学模块。它采用紧凑的 $4.8 \times 2.8\text{ mm}$ 光学 LGA 封装，集成 **850 nm VCSEL 激光发射器**、飞行时间（ToF）接近测距仪和高精度 16 位**环境光传感器（ALS）**。

与易受目标颜色或反射率影响的红外强度接近传感器不同，VL6180X 测量光的精确往返飞行时间。它可测量 **$0\text{ mm}$ 至 $100\text{ mm}$**（标称 $10\text{ cm}$，暗条件下可达 $400\text{ mm}$）的短距离，分辨率 1 mm，同时通过 $I^2C$（**`0x29`**）测量 **$0.1\text{ Lux}$ 至 $100,000\text{ Lux}$** 的环境照度。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（扩展板含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 2.6 V 至 3.0 V DC（标称 2.8 V） |
| **接口** | $I^2C$ 快速模式（最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x29` |
| **接近范围** | $0\text{ mm}$ 至 $100\text{ mm}$（标准 $0\text{ to }10\text{ cm}$，最高 $40\text{ cm}$） |
| **环境光传感器（ALS）**| $0.1\text{ Lux}$ 至 $100,000\text{ Lux}$（16 位输出） |
| **激光发射器** | 850 nm VCSEL（1 类人眼安全） |
| **距离分辨率** | 1.0 mm 绝对距离精度 |
| **控制引脚** | `SHDN` / `GPIO0`（低电平有效关断），`GPIO1`（中断输出） |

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
| 5 | `GPIO0` / `SHDN`| 数字输入 | 低电平有效关断输入 |
| 6 | `GPIO1`| 数字输出 | 低电平有效可编程中断输出 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 测距电流 | $I_{ranging}$| — | 15 | 25 | mA | 活动 10 Hz 测距 |
| 待机电流 | $I_{sd}$ | — | 1.0 | 5.0 | µA | `SHDN` 接 GND |
| 接近距离范围| $Dist$ | 0 | — | 100 | mm | 标准目标（100% 白） |
| ALS 测量范围 | $ALS$ | 0.1 | — | 100000 | Lux | 高动态范围 |
| 收敛时间 | $t_{conv}$ | — | 10 | 15 | ms | 距离测量周期 |

## 距离与环境光双模工作

VL6180X 包含两个独立的传感器子系统：
1. **飞行时间测距仪：** 无论目标反射率如何（黑纸、白纸或镜子），都以毫米为单位测量距离。
2. **环境光光电二极管：** 通过内部增益选择（$1.0 \times \dots 40.0 \times$）测量环境照度（Lux）。

## 接线

| VL6180X 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_VL6180X 库）

```cpp
#include <Wire.h>
#include "Adafruit_VL6180X.h"

Adafruit_VL6180X vl = Adafruit_VL6180X();

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit VL6180X ToF & ALS Test");

  if (!vl.begin()) {
    Serial.println("Failed to find VL6180X sensor! Check I2C wiring.");
    while (1);
  }
}

void loop() {
  float lux = vl.readLux(VL6180X_ALS_GAIN_5);
  uint8_t range = vl.readRange();
  uint8_t status = vl.readRangeStatus();

  if (status == VL6180X_ERROR_NONE) {
    Serial.print("Distance: "); Serial.print(range); Serial.print(" mm | ");
  }
  Serial.print("Ambient Light: "); Serial.print(lux); Serial.println(" Lux");

  delay(200);
}
```

## 常见错误

- **期望长距离测量（> 10 cm）：** VL6180X 针对短距离精度（$0\dots 10\text{ cm}$）优化。若需 2m 或 4m 的更长距离，请改用 VL53L0X 或 VL53L1X。
- **忘记与其他 ToF 传感器的地址冲突：** VL6180X 使用固定地址 `0x29`，若在同一 $I^2C$ 总线上放置 VL53L0X 和 VL53L1X 且未使用 `XSHUT`/`SHDN` 引脚重新寻址序列，会发生冲突。

## 注释

- **VL6180X 与 VL53L0X 与 VCNL4010：** VL6180X 测量 0–10 cm ToF + Lux；VL53L0X 测量 30 mm–2000 mm ToF；VCNL4010 测量红外反射幅度。
