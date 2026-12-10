## 概述

**VEML7700** 是 Vishay Semiconductors 制造的 16 位高精度数字环境光传感器（ALS）。它面向显示亮度控制、背光调光和气象站监测设计，采用 Vishay 专有 *Filtron* 技术，光谱响应与人眼匹配（峰值 $550\text{ nm}$）。

VEML7700 提供从 **0.0036 Lux 至 120,000 Lux** 的极大动态范围（可分辨亚勒克斯月光直至直射全日照）、可编程增益设置（$\frac{1}{8}, \frac{1}{4}, 1, 2$）、可调积分时间（$25\text{ ms}$ 至 $800\text{ ms}$）以及 $I^2C$ 通信，广泛用于 Adafruit 和 ESPHome 传感器节点。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 的扩展板） |
| **IC 电源电压（`VDD`）** | 2.5 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$（标准 100 kHz / 快速 400 kHz） |
| **固定 $I^2C$ 地址** | `0x10` |
| **动态范围** | 0.0036 Lux 至 120,000 Lux |
| **分辨率** | 16 位数字输出 |
| **工作电流** | 活动 $45\ \mu\text{A}$ / 关断 $0.5\ \mu\text{A}$ |

## 引脚图

```pinout
module
```

标准 4 引脚 0.1"（2.54 mm）排针或 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{DD}$ | — | 45 | 100 | µA | 积分时间 100 ms |
| 关断电流 | $I_{sd}$ | — | 0.5 | 1.0 | µA | 软件关断 |
| 最小分辨率 | $Lux_{min}$| — | 0.0036 | — | Lux/digit | 增益 = 2，$t_{int} = 800\text{ ms}$ |
| 最大可测照度 | $Lux_{max}$| — | 120000 | — | Lux | 增益 = $\frac{1}{8}$，$t_{int} = 25\text{ ms}$ |
| 峰值灵敏度波长| $\lambda_p$| — | 550 | — | nm | 与人眼明视觉响应匹配 |

## $I^2C$ 寄存器映射

VEML7700 使用 16 位寄存器字（地址 `0x10`）：

| 命令（8 位） | 寄存器名称 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| `0x00` | `ALS_CONF` | R/W | `0x0001` | 配置：增益、积分时间、持续性、关断 |
| `0x01` | `ALS_WH` | R/W | `0x0000` | 中断高阈值窗口 |
| `0x02` | `ALS_WL` | R/W | `0x0000` | 中断低阈值窗口 |
| `0x04` | `ALS_DATA` | 读 | — | 16 位原始 ALS 照度数据 |
| `0x05` | `WHITE_DATA` | 读 | — | 16 位原始白光通道数据 |

## Lux 计算与增益倍率

$$ \text{Lux} = \text{Raw ALS Code} \times \text{Resolution Scale Factor} $$

在默认设置下（$\text{Gain} = 1$，$\text{Integration Time} = 100\text{ ms}$），分辨率倍率为 **$0.0576\text{ Lux/digit}$**。

高照度非线性补偿公式（原始 Lux $> 1000$）：

$$ \text{Lux}_{corrected} = 6.0135 \times 10^{-13} \times L^4 - 9.3924 \times 10^{-9} \times L^3 + 8.1488 \times 10^{-5} \times L^2 + 1.0023 \times L $$

## 接线

| VEML7700 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例

```cpp
#include <Wire.h>
#include "Adafruit_VEML7700.h"

Adafruit_VEML7700 veml = Adafruit_VEML7700();

void setup() {
  Serial.begin(9600);
  while (!Serial) delay(10);

  Serial.println("Initializing VEML7700...");
  if (!veml.begin()) {
    Serial.println("VEML7700 not found! Check wiring.");
    while (1);
  }
  Serial.println("VEML7700 online.");

  veml.setGain(VEML7700_GAIN_1);
  veml.setIntegrationTime(VEML7700_IT_100MS);
}

void loop() {
  float lux = veml.readLux();
  Serial.print("Ambient Light: ");
  Serial.print(lux);
  Serial.println(" Lux");

  delay(1000);
}
```

## 常见错误

- **I²C 地址冲突：** VEML7700 使用固定硬编码地址（`0x10`）。将多个 VEML7700 接到同一 $I^2C$ 总线需使用 $I^2C$ 多路复用器（如 TCA9548A）。
- **户外强光下削顶：** 在默认增益（$\times 1$）下，原始输出在约 3,700 Lux 处削顶。户外日照测量请将增益设为 $\frac{1}{8}$（`VEML7700_GAIN_1_8`）、积分时间设为 $25\text{ ms}$。

## 注释

- **VEML7700 与 BH1750：** VEML7700 灵敏度显著更高（$0.0036\text{ Lux}$ 对 $1.0\text{ Lux}$），动态范围更宽。
