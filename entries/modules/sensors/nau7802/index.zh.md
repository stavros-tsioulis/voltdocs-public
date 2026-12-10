## 概述

**NAU7802** 是由 Nuvoton Technology 制造的 24 位双通道精密 Sigma-Delta 模数转换器（ADC）。它针对称重秤、工业过程控制和测力计测量进行了优化，可直接连接惠斯通电桥应变片式称重传感器。

NAU7802 集成了低噪声可编程增益放大器（PGA，增益最高 **$\times 128$**）、双差分输入通道（通道 1 和 2）、用于称重传感器激励电源的内置低压差（LDO）稳压器以及 **$I^2C$ 接口（`0x2A`）**，是替代位操作式 HX711 芯片的现代高精度方案。它原生支持 ESPHome、SparkFun Qwiic 库和 Arduino。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 5.5 V DC（标称 3.3 V 或 5.0 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x2A` |
| **ADC 分辨率** | 24 位 Sigma-Delta ADC（10 SPS 时有效 ENOB 为 $23$ 位） |
| **差分通道** | 2 个差分输入通道（Ch1 用于称重传感器，Ch2 用于第二个传感器 / 电池） |
| **可编程增益（PGA）**| $\times 1, \times 2, \times 4, \times 8, \times 16, \times 32, \times 64, \times 128$ |
| **采样率** | 10 SPS、20 SPS、40 SPS、80 SPS、320 SPS（每秒采样数） |
| **称重传感器激励 LDO**| 内置可编程 LDO 稳压器（输出 $2.4\text{V}$ 至 $4.5\text{V}$） |

## 引脚图

```pinout
module
```

扩展板模块排针与 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+2.7 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `E+` / `AVDD` | 电源输出 | 送往称重传感器正极的激励电压输出 |
| 6 | `E-` / `AGND` | 电源输出 | 送往称重传感器负极的激励地 |
| 7 | `A+` / `IN1P` | 模拟输入 | 通道 1 正差分输入（称重传感器绿色线） |
| 8 | `A-` / `IN1N` | 模拟输入 | 通道 1 负差分输入（称重传感器白色线） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 活动工作电流| $I_{CC}$ | — | 2.1 | 3.0 | mA | 活动转换状态 |
| 掉电电流 | $I_{pd}$ | — | 1.0 | 5.0 | µA | 睡眠模式 |
| PGA 增益（$\times 128$） | $G_{128}$ | — | 128 | — | V/V | 满量程输入电压 $\pm 19.5\text{ mV}$ |
| 输入参考噪声 | $V_{noise}$ | — | 50 | — | nV RMS | 10 SPS、增益 $\times 128$ 时 |
| 内部 LDO 电压 | $V_{AVDD}$| 2.4 | 3.3 | 4.5 | V | 可配置激励输出 |
| 失调温度漂移 | $Drift_{off}$| — | 5 | — | nV/°C | 温度补偿 |

## 称重传感器接线（标准 4 线惠斯通电桥）

| NAU7802 端子 | → | 称重传感器线色 | 功能 |
|---|---|---|---|
| `E+` | | 红色线 | 激励正极（$V_{EXC+}$） |
| `E-` | | 黑色线 | 激励负极 / 地（$V_{EXC-}$） |
| `A+` | | 绿色线 | 信号正极（$V_{SIG+}$） |
| `A-` | | 白色线 | 信号负极（$V_{SIG-}$） |

## 接线

| NAU7802 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（SparkFun NAU7802 Arduino 库）

```cpp
#include <Wire.h>
#include "SparkFun_NAU7802_Arduino_Library.h"

NAU7802 myScale;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("NAU7802 24-Bit Scale Test");

  if (!myScale.begin()) {
    Serial.println("NAU7802 not detected! Check I2C wiring.");
    while (1);
  }

  // 为应变片式称重传感器设置增益 128
  myScale.setGain(NAU7802_GAIN_128);
  // 将采样率设为 10 SPS 以获得最大噪声滤波
  myScale.setSampleRate(NAU7802_SPS_10);
  // 校准内部 ADC 失调
  myScale.calibrateAFE();

  Serial.println("Scale initialized. Zeroing...");
}

void loop() {
  if (myScale.available()) {
    int32_t rawReading = myScale.getReading();
    Serial.print("Raw 24-bit ADC Reading: "); Serial.println(rawReading);
  }
  delay(100);
}
```

## 常见错误

- **将 NAU7802 与 HX711 库混用：** NAU7802 使用标准 $I^2C$（`0x2A`）；HX711 使用专有的 2 引脚位操作脉冲时钟接口。请勿将 HX711 Arduino 库用于 NAU7802。
- **忘记内部 AFE 校准：** 上电时调用 `calibrateAFE()`，以便在称重去皮前消除内部 ADC 和 PGA 失调电压误差。

## 备注

- **NAU7802 与 HX711、ADS1232 对比：** NAU7802 使用 $I^2C$（释放 GPIO 引脚），并在软件中提供可编程增益、通道切换和内部 LDO 控制。
