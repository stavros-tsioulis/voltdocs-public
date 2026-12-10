## 概述

**SHTC3** 是 Sensirion 设计的紧凑型超低功耗数字相对湿度与温度传感器。它采用微型 $2.0 \times 2.0\text{ mm}$ 4 引脚 DFN 封装，专为电池供电可穿戴设备、智能手机、智能标签和低功耗 IoT 传感器节点设计。

SHTC3 提供典型 **$\pm 2.0\%\ \text{RH}$** 和 **$\pm 0.2^\circ\text{C}$** 的精度，可在 **$1.62\text{V}$ 至 $3.6\text{V}$ DC** 的宽电源范围内工作。它具有仅消耗 **$0.15\ \mu\text{A}$** 的自动低功耗睡眠模式、快速唤醒时间（$240\ \mu\text{s}$）以及 $I^2C$ 接口（**`0x70`**）。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 稳压器的扩展板模块） |
| **IC 电源电压（`VDD`）** | 1.62 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$ 快速模式（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x70` |
| **湿度范围与精度**| $0\%\text{ to }100\%\text{ RH}$（典型 $\pm 2.0\%\ \text{RH}$） |
| **温度范围与精度**| $-40^\circ\text{C}\text{ to }+125^\circ\text{C}$（典型 $\pm 0.2^\circ\text{C}$） |
| **唤醒时间** | 从睡眠到活动测量 $240\ \mu\text{s}$ |
| **睡眠电源电流** | $0.15\ \mu\text{A}$（$150\text{ nA}$） |

## 引脚图

```pinout module
```

扩展板模块 4 引脚排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电流 | $I_{CC}$ | — | 270 | 430 | µA | 活动测量 |
| 睡眠电流 | $I_{sleep}$ | — | 0.15 | 0.6 | µA | 睡眠模式 |
| 温度精度（$10^\circ\text{C}\dots 55^\circ\text{C}$）| $T_{acc}$ | -0.2 | $\pm 0.2$ | +0.2 | °C | 典型精度 |
| 湿度精度（$20\%\dots 80\%$）| $RH_{acc}$ | -2.0 | $\pm 2.0$ | +2.0 | % RH | 在 $25^\circ\text{C}$ |
| 高精度测量时间| $t_{meas}$ | — | 10.8 | 12.1 | ms | 正常功耗模式 |

## $I^2C$ 命令与计算

- **唤醒命令：** `0x3517`（读取测量值前必须发送）。
- **睡眠命令：** `0xB098`（使芯片进入 $150\text{ nA}$ 睡眠模式）。
- **测量正常功耗（时钟延展）：** `0x7CA2`
- **测量低功耗（时钟延展）：** `0x6458`

### 温度计算（$^\circ\text{C}$）

$$ \text{Temperature } (^\circ\text{C}) = -45.0 + 175.0 \times \left( \frac{\text{Raw 16-bit Temp Register}}{65536} \right) $$

### 相对湿度计算（$\%\text{ RH}$）

$$ \text{Relative Humidity } (\%\text{ RH}) = 100.0 \times \left( \frac{\text{Raw 16-bit RH Register}}{65536} \right) $$

## 接线

| SHTC3 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（SparkFun SHTC3 Arduino 库）

```cpp
#include <Wire.h>
#include "SparkFun_SHTC3.h"

SHTC3 mySHTC3;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("SparkFun SHTC3 Sensor Test");

  while (mySHTC3.begin() != SHTC3_Status_Nominal) {
    Serial.println("SHTC3 initialization failed! Retrying...");
    delay(1000);
  }
}

void loop() {
  SHTC3_Status_TypeDef status = mySHTC3.update();

  if (status == SHTC3_Status_Nominal) {
    Serial.print("Temperature: "); Serial.print(mySHTC3.toDegC()); Serial.print(" °C | ");
    Serial.print("Humidity: "); Serial.print(mySHTC3.toPercent()); Serial.println(" % RH");
  }

  delay(2000);
}
```

## 常见错误

- **忘记发送唤醒命令（`0x3517`）：** SHTC3 启动后进入睡眠模式以节省电池电量。未发送唤醒命令就发送测量命令会导致 $I^2C$ 上的 NACK 响应。
- **期望地址为 `0x40`：** 与 SHT21、HTU21D 或 HDC1080 不同，SHTC3 使用 $I^2C$ 地址 **`0x70`**。

## 注释

- **SHTC3 与 SHT40：** SHTC3 使用 $I^2C$ 地址 `0x70` 并需要手动唤醒/睡眠命令；SHT40 使用地址 `0x44` 并自动睡眠。
