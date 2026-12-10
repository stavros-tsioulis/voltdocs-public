## 概述

**MCP9808** 是由 Microchip Technology 制造的高精度数字温度传感器。它可在 **$2.7\text{V}$ 至 $5.5\text{V}$ DC** 的宽电源范围内工作，并通过 $I^2C$ 总线将温度转换为 16 位数字字。

MCP9808 在 $-40^\circ\text{C}$ 至 $+125^\circ\text{C}$ 范围内典型精度为 **$\pm 0.25^\circ\text{C}$**（保证最大 $\pm 0.5^\circ\text{C}$），提供四种用户可选的测量分辨率（$0.5^\circ\text{C}, 0.25^\circ\text{C}, 0.125^\circ\text{C}$ 以及**默认 $0.0625^\circ\text{C}$**）。它包含可编程的上限、下限和临界温度限值寄存器，并带有一个硬件 `ALERT` 输出引脚。

## 快速参考

| | |
|---|---|
| **工作电压（`VDD`）** | 2.7 V 至 5.5 V DC（标称 3.3 V 或 5.0 V） |
| **接口** | $I^2C$ / SMBus（最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x18`（`A0`、`A1`、`A2` 接 GND） |
| **可配置地址** | 8 个不同地址（通过 3 个地址引脚选择 `0x18` 至 `0x1F`） |
| **典型精度（$-40^\circ\text{C}$ 至 $+125^\circ\text{C}$）**| 典型 $\pm 0.25^\circ\text{C}$ / 最大 $\pm 0.5^\circ\text{C}$ |
| **默认分辨率** | 16 位（每 LSB $0.0625^\circ\text{C}$ / $1/16^\circ\text{C}$） |
| **转换时间** | $0.0625^\circ\text{C}$ 分辨率下 250 ms / $0.5^\circ\text{C}$ 分辨率下 30 ms |
| **工作电流** | 活动 $200\ \mu\text{A}$ / 关断模式 $0.1\ \mu\text{A}$ |

## 引脚图（8 引脚 MSOP 封装与扩展板排针）

```pinout
module
```

```
             ┌───┴───┐
          VDD ─┤ 1    8├─ GND
          SCL ─┤ 2    7├─ A0
          SDA ─┤ 3    6├─ A1
        ALERT ─┤ 4    5├─ A2
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VDD` | 电源 | 电源输入（+2.7 V 至 +5.5 V DC） |
| 2 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 3 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 4 | `ALERT` | 数字输出 | 可编程温度报警输出引脚（开漏） |
| 5 | `A2` | 数字输入 | $I^2C$ 地址位 2（默认 GND） |
| 6 | `A1` | 数字输入 | $I^2C$ 地址位 1（默认 GND） |
| 7 | `A0` | 数字输入 | $I^2C$ 地址位 0（默认 GND） |
| 8 | `GND` | 电源 | 地参考（0 V） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 活动电源电流 | $I_{DD}$ | — | 200 | 400 | µA | 活动采样状态 |
| 关断电流 | $I_{sd}$ | — | 0.1 | 2.0 | µA | 软件关断模式 |
| 精度（$-20^\circ\text{C} \dots +100^\circ\text{C}$）| $T_{acc1}$ | -0.5 | $\pm 0.25$ | +0.5 | °C | 最大误差界限 |
| 精度（$-40^\circ\text{C} \dots +125^\circ\text{C}$）| $T_{acc2}$ | -1.0 | $\pm 0.5$ | +1.0 | °C | 完整工作范围 |
| LSB 分辨率（$Mode = 3$）| $Res_3$ | — | 0.0625 | — | °C | 16 位二进制补码 |

## 数据格式与摄氏度计算

环境温度寄存器（**`0x05`**）返回的 16 位字格式如下：

- **位 15–13：** 标志位（`Sign`、`T_CRIT`、`T_UPPER`、`T_LOWER`）。
- **位 12：** 符号位（$0 = \text{Positive}, 1 = \text{Negative}$）。
- **位 11–0：** 以 $0.0625^\circ\text{C}$ 为步进的 12 位温度值。

### 正温度计算

$$ \text{Temperature } (^\circ\text{C}) = \frac{\text{Raw Register Value } \& \text{ 0x1FFF}}{16.0} $$

### 负温度计算（符号位 12 = 1）

$$ \text{Temperature } (^\circ\text{C}) = 256.0 - \frac{\text{Raw Register Value } \& \text{ 0x1FFF}}{16.0} $$

## 接线

| MCP9808 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VDD` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_MCP9808 库）

```cpp
#include <Wire.h>
#include "Adafruit_MCP9808.h"

Adafruit_MCP9808 tempsensor = Adafruit_MCP9808();

void setup() {
  Serial.begin(115200);
  while (!Serial) delay(10);

  Serial.println("MCP9808 High-Accuracy Temperature Sensor Test");

  // 默认地址 0x18
  if (!tempsensor.begin(0x18)) {
    Serial.println("MCP9808 not found! Check I2C wiring.");
    while (1);
  }

  // 将分辨率设为模式 3（0.0625°C 分辨率，250ms 转换）
  tempsensor.setResolution(3);
  Serial.println("MCP9808 initialized.");
}

void loop() {
  tempsensor.wake(); // 唤醒传感器

  float c = tempsensor.readTempC();
  float f = c * 9.0 / 5.0 + 32.0;

  Serial.print("Temperature: "); Serial.print(c, 4); Serial.print(" °C | ");
  Serial.print(f, 4); Serial.println(" °F");

  tempsensor.shutdown_modes(1); // 休眠以节省功耗
  delay(2000);
}
```

## 常见错误

- **让 `A0`、`A1`、`A2` 悬空：** 在独立 IC 扩展板上，地址引脚 `A0`、`A1`、`A2` 必须上拉到 GND 或 VDD。地址引脚悬空会导致 $I^2C$ 地址在 `0x18` 与 `0x1F` 之间变化。
- **PCB 热传导：** 将传感器安装在远离发热电源的位置，以免测量到 PCB 热量而不是环境空气温度。

## 备注

- **MCP9808 与 TMP117、DS18B20 对比：** MCP9808 通过 $I^2C$ 提供 $\pm 0.25^\circ\text{C}$ 精度；TMP117 提供 $\pm 0.1^\circ\text{C}$ 医疗级精度；DS18B20 通过 1-Wire 提供 $\pm 0.5^\circ\text{C}$ 精度。
