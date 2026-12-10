## 概述

**AS5600** 是 ams OSRAM 制造的 12 位可编程非接触式磁旋转位置传感器。将它直接放在固定在旋转轴上的小型**径向充磁圆片磁铁**的正上方或正下方，即可测量整个 **$360^\circ$ 旋转**范围内的绝对角度位置，分辨率为 **$0.087^\circ$**（每圈 4,096 个位置）。

机械电位器或光学编码器会因物理电刷磨损或灰尘污染而失效，而 AS5600 完全非接触工作，没有机械摩擦。它同时提供三种输出模式：**$I^2C$ 接口（`0x36`）**、**12 位 PWM 输出**和**比例式模拟电压输出（$10\%\text{ to }90\%\ V_{DD}$）**。它广泛用于机器人关节编码器、FOC 无刷电机闭环控制器（SimpleFOC）和自制方向盘。

## 快速参考

| | |
|---|---|
| **工作电压（`VDD`）** | 3.0 V 至 3.6 V DC（3.3V 模式）或 4.5 V 至 5.5 V DC（5.0V 模式） |
| **接口** | $I^2C$ 快速模式（最高 1.0 MHz）、12 位 PWM 或比例式模拟 |
| **固定 $I^2C$ 地址** | `0x36` |
| **角度分辨率** | 12 位（每圈 4,096 步 / 每步 $0.087^\circ$） |
| **角度范围** | $0^\circ$ 至 $360^\circ$（起始/结束零点可编程） |
| **磁铁要求** | 径向充磁钕磁柱（例如 $6\text{ mm} \times 2.5\text{ mm}$） |
| **气隙距离** | IC 表面上方 $0.5\text{ mm}$ 至 $3.0\text{ mm}$ |
| **工作电流** | 活动 $6.5\text{ mA}$ / 低功耗模式 $1.5\ \mu\text{A}$ |

## 引脚分布（SOIC-8 封装与转接排针）

```pinout
module
```

```
             ┌───┴───┐
          VDD ─┤ 1    8├─ VDD5V
          VDD3V3┤ 2   7├─ PGO
          OUT ─┤ 3    6├─ SDA
          GND ─┤ 4    5├─ SCL
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VDD` | 电源 | 电源输入（+3.3V 或 +5V） |
| 2 | `VDD3V3`| 电源 | 内部 3.3V LDO 输出（5V 模式下接 3.3V 电源轨或 100nF 电容） |
| 3 | `OUT` | 模拟 / PWM | 比例式模拟电压输出或 12 位 PWM 输出 |
| 4 | `GND` | 电源 | 接地参考（0 V） |
| 5 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 6 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 7 | `PGO` | 数字输入 | 编程选项引脚（拉低以进行 I2C 操作） |
| 8 | `DIR` | 数字输入 | 方向选择引脚（GND = 顺时针递增，VDD = 逆时针递增） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（5V 模式） | $V_{DD5V}$ | 4.5 | 5.0 | 5.5 | V | $VDD3V3$ 输出接 100nF 电容 |
| 供电电压（3.3V 模式）| $V_{DD3V3}$| 3.0 | 3.3 | 3.6 | V | $VDD5V$ 与 $VDD3V3$ 相连 |
| 角度分辨率 | $Res$ | — | 12 | — | 位 | 每圈 4,096 个计数 |
| 角度精度 | $Err_{angle}$| -1.0 | $\pm 0.5$ | +1.0 | deg | $25^\circ\text{C}$ 下整个 $360^\circ$ 范围 |
| 采样率 | $f_{sample}$ | — | 55 | — | µs | 输出刷新延迟 |
| 磁铁气隙 | $Gap$ | 0.5 | 1.5 | 3.0 | mm | 中心对准容差 $\pm 0.25\text{ mm}$ |
| PWM 频率 | $f_{PWM}$ | 110 | 115 | 120 | Hz | 12 位分辨率 PWM |

## $I^2C$ 角度寄存器与计算

- **RAW ANGLE 寄存器（`0x0C`–`0x0D`）：** 未滤波的 12 位角度（$0\dots 4095$）。
- **ANGLE 寄存器（`0x0E`–`0x0F`）：** 带零点偏移的缩放后 12 位角度（$0\dots 4095$）。

$$ \text{Angle (Degrees)} = \left( \frac{\text{12-bit Register Value}}{4096} \right) \times 360.0^\circ $$

$$ \text{Angle (Radians)} = \left( \frac{\text{12-bit Register Value}}{4096} \right) \times 2\pi $$

## 接线

| AS5600 转接板引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `DIR` | | GND | GND | 接 GND 使顺时针角度递增 |

## 示例（Arduino AS5600 $I^2C$ 读取）

```cpp
#include <Wire.h>

const int AS5600_ADDR = 0x36;
const int RAW_ANGLE_REG = 0x0C;

uint16_t readRawAngle() {
  Wire.beginTransmission(AS5600_ADDR);
  Wire.write(RAW_ANGLE_REG);
  Wire.endTransmission();

  Wire.requestFrom(AS5600_ADDR, 2);
  if (Wire.available() >= 2) {
    uint8_t highByte = Wire.read();
    uint8_t lowByte  = Wire.read();
    return ((uint16_t)highByte << 8) | lowByte;
  }
  return 0;
}

void setup() {
  Serial.begin(115200);
  Wire.begin();
  Serial.println("AS5600 Contactless Magnetic Encoder Online");
}

void loop() {
  uint16_t rawAngle = readRawAngle();
  float degrees = (rawAngle / 4096.0) * 360.0;

  Serial.print("Raw 12-bit Count: "); Serial.print(rawAngle);
  Serial.print(" | Angle: "); Serial.print(degrees, 2); Serial.println("°");

  delay(100);
}
```

## 常见错误

- **使用轴向充磁的磁铁：** AS5600 需要**径向充磁的圆片磁铁**（南极和北极在圆面上并排分开）。使用标准轴向磁铁（磁极在上下两面）会得到静止不变的读数。
- **电源引脚接错（3.3V 与 5V）：** 5V 工作时，向 `VDD5V` 供 5V，并在 `VDD3V3` 上接一个 $100\text{ nF}$ 电容。3.3V 工作时，把 `VDD5V` 直接短接到 `VDD3V3`。

## 备注

- **AS5600 与 AS5048A 对比：** AS5600 使用 $I^2C$/模拟/PWM（精度 $0.087^\circ$）；AS5048A 使用高速 SPI（14 位精度 $0.0219^\circ$）。
