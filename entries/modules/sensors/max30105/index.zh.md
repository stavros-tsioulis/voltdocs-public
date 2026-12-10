## 概述

**MAX30105** 是由 Maxim Integrated（Analog Devices）制造的高灵敏度光学传感器模块。它针对颗粒检测、烟雾/火灾报警探测和 PPG 生物特征监测进行了优化，集成了**三个内部 LED**（红光 660 nm、红外 880 nm、绿光 537 nm）、高灵敏度光电探测器、环境光抑制光学元件以及低噪声 **18 位 Delta-Sigma ADC**。

虽然与 MAX30102 等仅用于生物特征的芯片类似，但 MAX30105 包含一个**绿光 LED**，在测量烟雾颗粒、空气中粉尘以及通过 $I^2C$（`0x57`）读取高分辨率心率/脉搏血氧（$SpO_2$）数据时具有更高的灵敏度。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（扩展板包含 1.8V 与 5V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 1.7 V 至 2.0 V DC（标称 1.8 V） |
| **LED 电源电压（`VLED`）**| 3.1 V 至 5.25 V DC（标称 5.0 V） |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x57` |
| **集成 LED** | 660 nm 红光、880 nm 红外光、537 nm 绿光 |
| **ADC 分辨率** | 18 位（每通道最多 262,144 个计数） |
| **可编程采样率** | 50 SPS 至 3,200 SPS（每秒采样数） |
| **内部 FIFO 缓冲** | 32 样本 FIFO 缓冲区 |

## 引脚图

```pinout
module
```

扩展板模块排针与 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `INT` | 数字输出 | 低电平有效中断输出（FIFO 将满 / 数据就绪） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 工作电流 | $I_{CC}$ | — | 0.6 | 1.2 | mA | 连续采样状态 |
| 关断电流 | $I_{sd}$ | — | 0.7 | 2.0 | µA | 软件关断模式 |
| LED 峰值波长（红光）| $\lambda_{Red}$| 650 | 660 | 670 | nm | 红光脉冲 LED |
| LED 峰值波长（红外） | $\lambda_{IR}$ | 870 | 880 | 890 | nm | 红外脉冲 LED |
| LED 峰值波长（绿光）| $\lambda_{Green}$| 520 | 537 | 550 | nm | 绿光烟雾/颗粒 LED |
| LED 电流范围 | $I_{LED}$ | 0.0 | — | 50.0 | mA | 可编程 8 位 DAC（$0.2\text{ mA}$ 步进） |

## 多 LED 光学颗粒检测原理

- **空气中颗粒 / 烟雾检测：** 当粉尘或烟雾进入光学腔体时，红光、红外和绿光 LED 发出的光会被颗粒散射到光电探测器上（Mie 散射）。
- **颗粒尺寸区分：** **绿光 LED（$537\text{ nm}$）**的短波长对细小烟雾颗粒（$\le 1.0\ \mu\text{m}$）散射强烈，而**红外光（$880\text{ nm}$）**对较大的粉尘颗粒（$\ge 2.5\ \mu\text{m}$）散射更强。比较各通道比值即可区分烟雾与粉尘。

## 接线

| MAX30105 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（SparkFun MAX30105 颗粒传感器库）

```cpp
#include <Wire.h>
#include "MAX30105.h"

MAX30105 particleSensor;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("SparkFun MAX30105 Particle Sensor Test");

  if (!particleSensor.begin(Wire, I2C_SPEED_FAST)) {
    Serial.println("MAX30105 not found! Check I2C wiring.");
    while (1);
  }

  // 将传感器配置为颗粒检测：411us 脉宽、100 SPS、400x ADC 范围
  byte ledBrightness = 0x1F; // 可选值：0=关闭 至 255=50mA
  byte sampleAverage = 4; // 可选值：1、2、4、8、16、32
  byte ledMode = 3; // 可选值：1 = 仅红光，2 = 红光 + 红外，3 = 红光 + 红外 + 绿光
  int sampleRate = 100; // 可选值：50、100、200、400、800、1000、1600、3200
  int pulseWidth = 411; // 可选值：69、118、215、411
  int adcRange = 4096; // 可选值：2048、4096、8192、16384

  particleSensor.setup(ledBrightness, sampleAverage, ledMode, sampleRate, pulseWidth, adcRange);
  Serial.println("MAX30105 Particle Sensor Active.");
}

void loop() {
  uint32_t red = particleSensor.getRed();
  uint32_t ir = particleSensor.getIR();
  uint32_t green = particleSensor.getGreen();

  Serial.print("Red: "); Serial.print(red);
  Serial.print(" | IR: "); Serial.print(ir);
  Serial.print(" | Green: "); Serial.println(green);

  delay(200);
}
```

## 常见错误

- **用不透明外壳遮盖传感器玻璃：** 光学窗口必须保持无遮挡，或使用高透光率透明玻璃保护（在 $500\text{--}900\text{ nm}$ 范围内透光率 $>90\%$）。
- **LED 电流驱动过大：** 以最大电流（$50\text{ mA}$）运行全部 3 个 LED 会导致 PCB 发热（$+2^\circ\text{C}\dots +4^\circ\text{C}$）。若需连续颗粒监测，请将 LED 亮度值保持在 $0x1F$（$6.4\text{ mA}$）以下。

## 备注

- **MAX30105 与 MAX30102、MAX30100 对比：** MAX30105 包含 3 个 LED（红光、红外、绿光），可用于颗粒/烟雾检测；MAX30102 包含 2 个 LED（红光、红外），用于脉搏血氧测量。
