## 概述

**APDS-9301** 是 Broadcom（原 Avago Technologies）制造的低电压 16 位数字环境光传感器（ALS）。它采用超小型 $2.6 \times 2.0\text{ mm}$ 6 引脚 ChipLED 封装，将照度（Lux）转换为数字 $I^2C$ 输出码。

APDS-9301 在单个芯片上集成两个积分型光电二极管：
- **通道 0（`CH0`）：** 同时检测可见光和红外（IR）光。
- **通道 1（`CH1`）：** 仅检测红外（IR）光。

通过在软件中从通道 0 减去通道 1，传感器可补偿环境红外背景辐射（来自白炽灯或阳光），在 **0.1 Lux 至 40,000 Lux** 的照度范围内提供符合人眼的光谱响应曲线。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 3.6 V DC（标称 3.0 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x39`（`ADDR` 引脚悬空）；可配置为 `0x29`（GND）或 `0x49`（VCC） |
| **动态范围** | 0.1 Lux 至 40,000 Lux |
| **内部 ADC** | 双 16 位积分型 ADC（CH0 与 CH1） |
| **工作电流** | 活动 $240\ \mu\text{A}$ / 掉电 $3.2\ \mu\text{A}$ |
| **中断输出** | 可编程阈值 `INT` 引脚 |

## 引脚图

```pinout
module
```

标准 5 引脚 0.1"（2.54 mm）扩展板模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（+2.7 V 至 +3.6 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 4 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 5 | `INT` | 数字输出 | 低电平有效中断输出（可编程照度阈值） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 2.7 | 3.0 | 3.6 | V | DC |
| 活动电源电流 | $I_{DD}$ | — | 240 | 350 | µA | 活动积分状态 |
| 掉电电流 | $I_{pd}$ | — | 3.2 | 6.0 | µA | 软件掉电 |
| $I^2C$ 时钟频率 | $f_{SCL}$ | 0 | 100 | 400 | kHz | 标准 / 快速模式 |
| 积分时间（13.7ms）| $t_{int1}$ | 13.0 | 13.7 | 14.4 | ms | 13 位最大计数（5,047） |
| 积分时间（101ms） | $t_{int2}$ | 96 | 101 | 106 | ms | 15 位最大计数（37,177） |
| 积分时间（402ms） | $t_{int3}$ | 382 | 402 | 422 | ms | 16 位最大计数（65,535） |

## $I^2C$ 协议与 Lux 计算

要根据原始通道读数（$CH0$ 和 $CH1$）计算真实 Lux：

1. **计算比值：** $R = \frac{CH1}{CH0}$。
2. **应用经验公式（$0 < R \le 0.52$）：**

$$ \text{Lux} = 0.0304 \times CH0 - 0.062 \times CH0 \times \left( \frac{CH1}{CH0} \right)^{1.4} $$

3. **高红外条件（$0.52 < R \le 0.65$）：**

$$ \text{Lux} = 0.0224 \times CH0 - 0.031 \times CH1 $$

## 接线

| APDS-9301 引脚 | → | Arduino Uno（3.3V 供电） | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 3.3V | 3.3V | **请勿接 5V** |
| `GND` | | GND | GND | 系统地 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |

## 示例

```cpp
#include <Wire.h>

#define APDS9301_ADDR 0x39

void setup() {
  Serial.begin(9600);
  Wire.begin();

  // 传感器上电（控制寄存器 0x80 = 0x03）
  Wire.beginTransmission(APDS9301_ADDR);
  Wire.write(0x80); // 命令字节 + 控制寄存器
  Wire.write(0x03); // 上电
  Wire.endTransmission();
}

void loop() {
  // 读取 CH0 LSB 与 MSB（寄存器 0x8C）
  Wire.beginTransmission(APDS9301_ADDR);
  Wire.write(0xAC); // 命令字 + 从 0x0C 开始的字读取
  Wire.endTransmission();

  Wire.requestFrom(APDS9301_ADDR, 2);
  uint16_t ch0 = Wire.read() | (Wire.read() << 8);

  Serial.print("Channel 0 (Visible+IR) Raw: ");
  Serial.println(ch0);

  delay(500);
}
```

## 常见错误

- **直接用 5V 电源轨给 `VCC` 供电：** APDS-9301 的绝对最大电源电压为 3.8V。供 5V 会损坏 ChipLED 封装。
- **$I^2C$ 写入时忘记命令位 `0x80`：** 每次向 APDS-9301 写寄存器地址，都必须设置命令字节的位 7（`0x80`）以指示有效的寄存器选择。

## 注释

- **APDS-9301 与 TSL2561：** Broadcom APDS-9301 与 ams TSL2561 具有功能相同的双通道架构和 $I^2C$ 命令寄存器。
