## 概述

**TMP36** 是 Analog Devices 制造的低电压精密摄氏温度传感器。它以 **$10\text{ mV/}^\circ\text{C}$** 提供与摄氏温度成比例的线性电压输出。

TMP36 专为单电源 2.7 V 至 5.5 V 工作设计（非常适合 ESP32 或 Raspberry Pi 等 3.3V 微控制器），在 $0^\circ\text{C}$ 时包含 **500 mV 直流偏置**。此偏置使传感器无需负电源轨即可测量低至 $-40^\circ\text{C}$ 的负温度。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 5.5 V DC |
| **输出比例因子** | $10.0\text{ mV / }^\circ\text{C}$（$-40^\circ\text{C}$ 时 $100\text{ mV}$，$0^\circ\text{C}$ 时 $500\text{ mV}$，$+25^\circ\text{C}$ 时 $750\text{ mV}$） |
| **温度范围** | $-40^\circ\text{C}$ 至 $+125^\circ\text{C}$ |
| **精度** | $+25^\circ\text{C}$ 时典型 $\pm 1.0\text{ }^\circ\text{C}$（全范围最大 $\pm 2.0\text{ }^\circ\text{C}$） |
| **静态电流** | 典型 50 µA |
| **关断电流** | 最大 0.5 µA |
| **封装选项** | TO-92（3 引脚塑料）、SOIC-8、SOT-23 |

## 引脚图

```pinout
package
```


### 标准 TO-92 塑料封装（平面朝向你，引脚朝下）

```
        ┌─────────┐
        │  TMP36  │
        └─────────┘
          │  │  │
          1  2  3
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（+2.7 V 至 +5.5 V DC） |
| 2 | `VOUT` | 模拟输出 | 电压输出（$500\text{ mV}$ 偏置 + $10\text{ mV/}^\circ\text{C}$） |
| 3 | `GND` | 电源 | 地（0 V） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{S}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| $0^\circ\text{C}$ 时输出电压 | $V_{0\text{C}}$ | 490 | 500 | 510 | mV | $T_A = 0^\circ\text{C}$ |
| 输出比例因子 | $S$ | 9.8 | 10.0 | 10.2 | mV/°C | $+25^\circ\text{C}$ |
| 精度 | $\Delta T$ | -2.0 | $\pm 1.0$ | +2.0 | °C | 全 $-40^\circ\text{C} \text{ to } +125^\circ\text{C}$ 范围 |
| 静态电流 | $I_{SY}$ | — | 50 | 65 | µA | $V_{S} = 3.3\text{ V}$ |
| 负载电容驱动 | $C_{L}$ | — | — | 1000 | pF | 无串联电阻 |

## 温度换算公式

要根据测得的输出电压（$V_{OUT}$，单位伏特）计算温度（$T$，单位 °C）：

$$T\text{ }(^\circ\text{C}) = \frac{V_{OUT}\text{ (in Volts)} - 0.500\text{ V}}{0.010\text{ V/}^\circ\text{C}} = (V_{OUT}\text{ (in mV)} - 500) \times 0.1$$

在 $3.3\text{ V}$ 微控制器上使用 10 位 ADC（$1024$ 级，$V_{REF} = 3300\text{ mV}$）时：

$$V_{OUT}\text{ (in mV)} = \frac{\text{ADC Reading} \times 3300\text{ mV}}{1024}$$

$$T\text{ }(^\circ\text{C}) = \frac{V_{OUT}\text{ (in mV)} - 500}{10}$$

## 接线

| TMP36 引脚 | → | 微控制器（Arduino Uno / ESP32） |
|---|---|---|
| 1（`VCC`） | | `3.3V`（或 `5V`） |
| 2（`VOUT`） | | 模拟输入引脚 `A0`（或 ESP32 ADC） |
| 3（`GND`） | | `GND` |

## 常见错误

- **混淆 LM35 与 TMP36 的计算：** LM35 在 $0^\circ\text{C}$ 时输出 $0\text{ mV}$，而 TMP36 在 $0^\circ\text{C}$ 时输出 **$500\text{ mV}$**。忘记减去 500 mV 会使温度读数偏高 $50^\circ\text{C}$！
- **引脚接反：** 交换 `VCC` 和 `GND` 会使封装迅速发热并损坏。
- **长导线导致 ADC 读数噪声：** 高电容负载（$>1000\text{ pF}$）会引起 $V_{OUT}$ 振荡。请在 $V_{OUT}$ 附近加入 $1\text{ k}\Omega$ 串联电阻，或在 $V_{CC}$ 与 $GND$ 之间加入 $0.1\text{ }\mu\text{F}$ 旁路电容。

## 注释

- TMP36 与 LM35 引脚兼容，但工作电源电压更低（最低 $2.7\text{ V}$，而 LM35 为 $4.0\text{ V}$）。
