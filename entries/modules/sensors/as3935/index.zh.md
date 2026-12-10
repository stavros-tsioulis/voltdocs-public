## 概述

**AS3935**（由 ams OSRAM 制造）是一款可编程的 *Franklin* 闪电传感器 IC，用于检测逼近的雷暴活动。它装在配有专门调谐的 **$500\text{ kHz}$ LC 天线线圈**的转接模块上，用于分析云中放电产生的射频（RF）电磁辐射。

AS3935 能在 **$1\text{ km}$ 至 $40\text{ km}$** 范围内以 14 个离散档位估算雷暴前沿距离，并能区分真正的闪电（云对地闪电和云内闪电）与人为电噪声（例如电机换向器、荧光灯启辉器和继电器）。它通过 $I^2C$ 或 SPI 通信，被用于个人雷暴预警设备、高尔夫球场气象站和 ESPHome 智能家居节点。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.4 V 至 5.5 V DC（标称 3.3 V） |
| **接口** | $I^2C$（最高 400 kHz）与 SPI（最高 2 MHz） |
| **默认 $I^2C$ 地址** | `0x03`（`ADD0` / `SI` 引脚为高） |
| **备用 $I^2C$ 地址** | `0x00`（`ADD0` / `SI` 引脚接 GND 为低） |
| **距离估算范围** | 1 km 至 40 km（共 14 档：40、37、34、31、27、24、20、17、14、12、10、7、5、1 km） |
| **射频中心频率** | 500 kHz（LC 谐振天线，用内部调谐电容校准） |
| **虚假噪声抑制** | 内置算法可抑制人为电噪声尖峰 |
| **工作电流** | 活动监听 $60\ \mu\text{A}$ / 掉电 $2\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

转接模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+2.4 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `SCL` / `SCK` | 数字输入 | $I^2C$ 串行时钟 / SPI 时钟 |
| 4 | `SDA` / `MOSI` | 数字输入 / 输出 | $I^2C$ 串行数据 / SPI 数据输入 |
| 5 | `MISO` / `ADD0`| 数字输出 | SPI 数据输出 / $I^2C$ 地址位 0 |
| 6 | `CS` | 数字输入 | 片选（高电平 = $I^2C$ 模式，低电平 = SPI 模式） |
| 7 | `SI` | 数字输入 | 接口选择（高电平 = $I^2C$ 模式，低电平 = SPI 模式） |
| 8 | `IRQ` | 数字输出 | 高电平有效中断输出（闪电 / 噪声事件时触发） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.4 | 3.3 | 5.5 | V | DC |
| 工作电源电流 | $I_{CC}$ | — | 60 | 100 | µA | 监听射频信号时 |
| 掉电电流 | $I_{pd}$ | — | 2.0 | 5.0 | µA | 掉电状态 |
| 天线谐振频率 | $f_{resonance}$| 490 | 500 | 510 | kHz | 通过内部 $0\dots 120\text{ pF}$ 电容调节 |
| 检测范围 | $Dist$ | 1 | — | 40 | km | 雷暴前沿距离 |
| 中断脉冲宽度 | $t_{IRQ}$ | — | 2 | — | ms | 高电平脉冲持续时间 |

## 工作原理与内部天线调谐

1. **射频感应：** 雷暴电弧会产生强烈的 VLF/LF 电磁脉冲。板上的 $500\text{ kHz}$ LC 电感线圈拾取这些波形的磁场分量。
2. **内部天线调谐（寄存器 `0x08`）：** 制造公差会改变 LC 线圈的电感量。AS3935 内置可切换的调谐电容（$0\text{ to }120\text{ pF}$，$8\text{ pF}$ 步进），可把天线谐振精确校准到 $500\text{ kHz} \pm 3.5\%$。
3. **中断处理：** 出现射频脉冲时 `IRQ` 拉高。主机 MCU 读取寄存器 `0x03`（中断状态）：
   - `0x01`：噪声电平过高（检测到人为干扰）。
   - `0x04`：检测到干扰。
   - `0x08`：**检测到闪电！** 读取寄存器 `0x07` 获得以 km 为单位的估算距离。

## 接线

| AS3935 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 3.3V / 5V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `SI`  | | 3.3V / 5V | 3.3V | **拉高以进入 $I^2C$ 模式** |
| `CS`  | | 3.3V / 5V | 3.3V | **拉高以进入 $I^2C$ 模式** |
| `IRQ` | | Digital D2 (INT0) | GPIO 4 | 高电平有效中断引脚 |

## 示例（SparkFun AS3935 库）

```cpp
#include <Wire.h>
#include "SparkFun_AS3935_I2C.h"

#define AS3935_ADDR 0x03
#define IRQ_PIN 2

SparkFun_AS3935_I2C lightning(AS3935_ADDR);
volatile bool lightningInt = false;

void lightningISR() {
  lightningInt = true;
}

void setup() {
  Serial.begin(115200);
  Wire.begin();

  pinMode(IRQ_PIN, INPUT);
  attachInterrupt(digitalPinToInterrupt(IRQ_PIN), lightningISR, RISING);

  if (!lightning.begin()) {
    Serial.println("AS3935 Lightning Sensor not found!");
    while (1);
  }

  // 设置使用环境：INDOOR（室内）或 OUTDOOR（室外）
  lightning.setIndoorOutdoor(INDOOR);
  
  // 把内部天线电容调到 500 kHz（例如 96 pF）
  lightning.tuneCapacitor(0x0C); 

  Serial.println("AS3935 Lightning Detector active and listening...");
}

void loop() {
  if (lightningInt) {
    lightningInt = false;
    
    // 读取中断来源
    int intVal = lightning.readInterruptReg();

    if (intVal == LIGHTNING) {
      byte distance = lightning.distanceToStorm();
      Serial.print("LIGHTNING STRIKE DETECTED! Estimated Distance: ");
      Serial.print(distance); Serial.println(" km");
    } else if (intVal == DISTURBER) {
      Serial.println("Electrical noise / disturber detected.");
    } else if (intVal == NOISE) {
      Serial.println("Noise floor too high.");
    }
  }
}
```

## 常见错误

- **在 $I^2C$ 模式下让 `SI` 或 `CS` 悬空：** 进行 $I^2C$ 通信时，`SI` 和 `CS` 都必须接到 3.3V 的高电平。
- **靠近开关电源或 Wi-Fi 天线放置：** 高频开关稳压器、Wi-Fi 路由器和笔记本屏幕会产生强烈的 $500\text{ kHz}$ 磁噪声，导致持续出现 `DISTURBER` 中断。请让传感器与开关电子设备至少保持 $1\text{ meter}$ 距离。

## 备注

- **AS3935 室内与室外模式：** 设置为 `INDOOR` 会提高低噪声增益；设置为 `OUTDOOR` 会降低增益，以避免开阔天空噪声下误触发。
