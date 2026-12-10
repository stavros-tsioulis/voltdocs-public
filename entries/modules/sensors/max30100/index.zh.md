## 概述

**MAX30100** 是由 Maxim Integrated（Analog Devices）制造的集成式脉搏血氧与心率监测 IC。它专为可穿戴健康监测器、健身追踪器和医疗诊断设备设计，通过 $I^2C$ 总线（`0x57`）从手指或耳垂接触处测量动脉血氧饱和度（$\text{SpO}_2\%$）和心率（BPM）。

MAX30100 采用微小的 14 引脚光学封装，集成了两个内部 LED（**660 nm 红光**和 **880 nm 红外光**）、高灵敏度光电探测器、环境光消除电路以及低噪声 **16 位 Delta-Sigma ADC**。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 1.8V LDO 的扩展板模块） |
| **IC 电源电压（`VDD`）** | 1.7 V 至 2.0 V DC（标称 1.8 V） |
| **LED 电源电压（`VLED`）**| 3.1 V 至 5.25 V DC（标称 3.3 V 或 5.0 V） |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x57` |
| **集成 LED** | 660 nm 红光与 880 nm 红外光 |
| **ADC 分辨率** | 16 位（每通道最多 65,536 个计数） |
| **采样率范围** | 50 SPS 至 1,000 SPS（每秒采样数） |
| **内部 FIFO 缓冲** | 16 样本 FIFO 缓冲区 |

## 引脚图

```pinout
module
```

标准 5 引脚扩展板模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 3 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 4 | `INT` | 数字输出 | 低电平有效中断输出引脚 |
| 5 | `GND` | 电源 | 地参考（0 V） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 0.6 | 1.2 | mA | 连续采样状态 |
| 关断电流 | $I_{sd}$ | — | 0.7 | 2.0 | µA | 软件关断模式 |
| 红光 LED 峰值波长 | $\lambda_{Red}$| 650 | 660 | 670 | nm | 含氧血液吸收 |
| 红外 LED 峰值波长 | $\lambda_{IR}$ | 870 | 880 | 890 | nm | 脱氧血液吸收 |
| LED 电流范围 | $I_{LED}$ | 0.0 | — | 50.0 | mA | 可编程 4 位 DAC（$0\dots 50\text{ mA}$） |

## 光电容积描记（PPG）与 $\text{SpO}_2$ 计算

1. **心率（BPM）：** 在心脏收缩期，血液涌入手指毛细血管，吸收更多红外光。测量红外通道上的交流周期峰值间隔即可得到每分钟心跳数（Beats Per Minute）。
2. **血氧饱和度（$\text{SpO}_2\%$）：** 氧合血红蛋白（$\text{HbO}_2$）吸收更多红外光（$880\text{ nm}$）；脱氧血红蛋白（$\text{Hb}$）吸收更多红光（$660\text{ nm}$）。

$$ R = \frac{(AC_{Red} / DC_{Red})}{(AC_{IR} / DC_{IR})} $$

$$ \text{SpO}_2\% = 110 - (25 \times R) $$

## 接线

| MAX30100 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

> [!WARNING]
> 紫色 PCB 的 LDO 电阻缺陷修复：
> - 廉价的紫色 MAX30100 扩展板存在制造错误：$4.7\text{ k}\Omega$ 上拉电阻被错误地接到 $1.8\text{V}$ 电源轨而不是 $3.3\text{V}$，从而拉低 $I^2C$ 线路，导致 3.3V/5V MCU 上出现 $I^2C$ 总线读取超时。
> - 请移除或更换紫色板上的 $4.7\text{ k}\Omega$ 电阻网络，或改用更新款的绿色/黑色 MAX30102 模块。

## 示例（Arduino `MAX30100_PulseOximeter` 库）

```cpp
#include <Wire.h>
#include "MAX30100_PulseOximeter.h"

#define REPORTING_PERIOD_MS 1000

PulseOximeter pox;
uint32_t lastReportTime = 0;

void onBeatDetected() {
  Serial.println("Heartbeat pulse detected!");
}

void setup() {
  Serial.begin(115200);
  Serial.println("Initializing MAX30100 Pulse Oximeter...");

  if (!pox.begin()) {
    Serial.println("MAX30100 FAILED to initialize! Check wiring & I2C voltage.");
    while (1);
  }

  pox.setOnBeatDetectedCallback(onBeatDetected);
}

void loop() {
  // 持续更新传感器读数
  pox.update();

  if (millis() - lastReportTime > REPORTING_PERIOD_MS) {
    Serial.print("Heart Rate: "); Serial.print(pox.getHeartRate()); Serial.print(" BPM");
    Serial.print(" | SpO2: "); Serial.print(pox.getSpO2()); Serial.println(" %");
    lastReportTime = millis();
  }
}
```

## 常见错误

- **手指按压力度过大：** 用力按压传感器会压扁皮肤毛细血管，阻断血流，导致交流脉搏检测为零。请将手指轻轻放在光学窗口上。
- **环境光干扰：** 明亮的室内灯光以 50/60 Hz 闪烁，会在光电二极管读数中引入噪声。若需临床级精度，请用深色布料遮住手指。

## 备注

- **MAX30100 与 MAX30102 对比：** MAX30100 采用较旧的 1.8V/3.3V 光学器件和 16 位分辨率；MAX30102 具备更新的 18 位 ADC、更高的信噪比以及改进的玻璃盖热绝缘。
