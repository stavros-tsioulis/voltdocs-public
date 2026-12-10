## 概述

**VEML6070** 是 Vishay Intertechnology 制造的集成 CMOS 数字紫外线（UV）光传感器 IC。它面向太阳紫外线指数监测、气象站、可穿戴晒伤指示器和紫外灯验证，可检测太阳 **UVA 光谱辐射（$320\text{ nm}$ 至 $400\text{ nm}$）**，峰值灵敏度在 $355\text{ nm}$。

VEML6070 采用紧凑的 $2.35 \times 1.8\text{ mm}$ OPLGA 封装，集成光电二极管阵列、低噪声前置放大器、16 位模数转换器和 $I^2C$ 接口。其独特之处在于使用**两个连续的 $I^2C$ 从机地址**：**`0x38`**（读取 LSB 数据字节并配置积分时间）和 **`0x39`**（读取 MSB 数据字节）。

## 快速参考

| | |
|---|---|
| **工作电压（`VDD`）** | 2.7 V 至 5.5 V DC（标称 3.3 V 或 5.0 V） |
| **光谱检测** | UVA 光谱（$320\text{ nm} \dots 400\text{ nm}$，峰值 $355\text{ nm}$） |
| **接口** | $I^2C$（最高 400 kHz） |
| **双 $I^2C$ 地址** | `0x38`（命令 / LSB 数据）与 `0x39`（MSB 数据） |
| **积分时间** | $1/2T$（$56.25\text{ ms}$）、$1T$（$112.5\text{ ms}$）、$2T$（$225\text{ ms}$）、$4T$（$450\text{ ms}$） |
| **ADC 分辨率** | 16 位数字输出计数（$0\dots 65,535$） |
| **工作电流** | 活动 $100\ \mu\text{A}$ / 软件关断 $1.0\ \mu\text{A}$ |
| **ACK 中断功能** | 可编程阈值中断输出引脚（`ACK`） |

## 引脚图

```pinout module
```

扩展板模块 5 引脚排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VDD` | 电源 | 电源输入（+2.7 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `ACK` | 数字输出 | 低电平有效阈值中断引脚 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 活动电源电流 | $I_{DD}$ | — | 100 | 250 | µA | $VDD = 3.3\text{V}$，活动采样 |
| 关断电流 | $I_{sd}$ | — | 1.0 | 15.0 | µA | 软件关断模式 |
| UVA 峰值灵敏度 | $\lambda_{peak}$| — | 355 | — | nm | 光谱响应峰值 |
| 紫外灵敏度（1T 模式） | $Sens$ | — | 5 | — | counts/$\mu\text{W/cm}^2$ | 太阳模拟器校准 |
| 积分时间（1T） | $t_{int\_1T}$| — | 112.5 | — | ms | RSET = 270 kΩ |

## 太阳紫外线指数计算表（$1T$ 积分时间）

| 原始 16 位 UV 计数范围 | 太阳紫外线指数等级 | 风险等级 |
|---|---|---|
| 0 至 560 | 0 至 2 | 低 |
| 561 至 1120 | 3 至 5 | 中等 |
| 1121 至 1493 | 6 至 7 | 高 |
| 1494 至 2054 | 8 至 10 | 很高 |
| $> 2055$ | 11+ | 极高 |

## 接线

| VEML6070 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VDD` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_VEML6070 库）

```cpp
#include <Wire.h>
#include "Adafruit_VEML6070.h"

Adafruit_VEML6070 uv = Adafruit_VEML6070();

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit VEML6070 UV Sensor Test");

  // 以 1T 积分模式初始化
  uv.begin(VEML6070_1_T);
}

void loop() {
  uint16_t uv_reading = uv.readUV();

  Serial.print("Raw UV Reading: "); Serial.print(uv_reading); Serial.print(" | Risk: ");

  if (uv_reading <= 560) {
    Serial.println("Low (0-2)");
  } else if (uv_reading <= 1120) {
    Serial.println("Moderate (3-5)");
  } else if (uv_reading <= 1493) {
    Serial.println("High (6-7)");
  } else if (uv_reading <= 2054) {
    Serial.println("Very High (8-10)");
  } else {
    Serial.println("Extreme (11+)");
  }

  delay(1000);
}
```

## 常见错误

- **期望 I²C 扫描器只找到一个地址：** VEML6070 响应**两个 $I^2C$ 地址**（`0x38` 和 `0x39`）。`0x38` 处理命令/LSB 数据；`0x39` 处理 MSB 数据。
- **玻璃窗阻挡紫外线：** 普通窗玻璃会阻挡 $90\%+$ 的 UVA 和 $99\%+$ 的 UVB。请在户外直射阳光下或专用紫外黑光灯下测试传感器。

## 注释

- **VEML6070 与 VEML6075 与 SI1145：** VEML6070 仅测量 UVA；VEML6075 同时测量 UVA 和 UVB 双通道；SI1145 通过红外/可见光光电二极管间接计算紫外线指数。
