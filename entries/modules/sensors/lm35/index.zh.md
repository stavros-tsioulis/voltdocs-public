## 概述

**LM35** 是 Texas Instruments 制造的精密集成电路温度传感器。其输出电压与摄氏温度成线性比例，比例为 **$10\text{ mV/}^\circ\text{C}$**。

与热敏电阻不同，LM35 无需外部校准或信号调理电路，在室温下即可提供典型 $\pm 0.25\text{ }^\circ\text{C}$ 的精度，在完整的 $-55^\circ\text{C}\text{ to }+150^\circ\text{C}$ 范围内为 $\pm 0.75\text{ }^\circ\text{C}$。它仅从电源抽取 60 µA，自热极小（静止空气中 $< 0.1\text{ }^\circ\text{C}$）。

## 快速参考

| | |
|---|---|
| **电源电压（`VCC`）** | 4.0 V 至 30.0 V DC |
| **输出比例因子** | $10.0\text{ mV / }^\circ\text{C}$（$0^\circ\text{C}$ 时 $0\text{ mV}$，$+25^\circ\text{C}$ 时 $250\text{ mV}$） |
| **温度范围（基本电路）** | $+2^\circ\text{C}$ 至 $+150^\circ\text{C}$ |
| **温度范围（带下拉的完整范围）** | $-55^\circ\text{C}$ 至 $+150^\circ\text{C}$ |
| **精度** | $+25^\circ\text{C}$ 时 $\pm 0.5\text{ }^\circ\text{C}$（LM35A 为 $\pm 0.25\text{ }^\circ\text{C}$） |
| **静态电流** | 典型 60 µA |
| **封装选项** | TO-92（3 引脚塑料）、SOIC-8、TO-46（金属壳） |

## 引脚图

```pinout
package
```


### 标准 TO-92 塑料封装（平面朝向你，引脚朝下）

```
        ┌─────────┐
        │  LM35   │
        └─────────┘
          │  │  │
          1  2  3
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（+4.0 V 至 +30.0 V DC） |
| 2 | `VOUT` | 模拟输出 | 与温度成线性比例的电压输出（$10\text{ mV/}^\circ\text{C}$） |
| 3 | `GND` | 电源 | 地（0 V） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{S}$ | 4.0 | 5.0 | 30.0 | V | DC |
| 输出比例因子 | $S$ | 9.9 | 10.0 | 10.1 | mV/°C | $+25^\circ\text{C}$ |
| 精度（LM35D） | $\Delta T$ | -1.5 | $\pm 0.6$ | +1.5 | °C | 在 $+25^\circ\text{C}$ |
| 非线性度 | $NL$ | — | $\pm 0.2$ | $\pm 0.5$ | °C | 全温度范围 |
| 静态电流 | $I_{S}$ | 43 | 56 | 133 | µA | $V_{S} = 5.0\text{ V}$ |
| 空气中自热 | $\Delta T_{self}$ | — | 0.08 | 0.1 | °C | 静止空气，TO-92 |

## 温度换算公式

将原始模数转换器（ADC）电压读数（$V_{OUT}$，单位伏特）转换为温度（$T$，单位 °C）：

$$T\text{ }(^\circ\text{C}) = \frac{V_{OUT}\text{ (in Volts)}}{0.010\text{ V/}^\circ\text{C}} = V_{OUT}\text{ (in mV)} \times 0.1$$

使用 $5.0\text{ V}$ 参考电压（$V_{REF} = 5000\text{ mV}$）的 10 位 ADC（$1024$ 级）时：

$$T\text{ }(^\circ\text{C}) = \left(\frac{\text{ADC Output} \times 5000\text{ mV}}{1024}\right) \times \frac{1}{10\text{ mV/}^\circ\text{C}} = \frac{\text{ADC Output} \times 500}{1024}$$

## 接线

| LM35 TO-92 引脚 | → | 微控制器（Arduino Uno / ESP32） |
|---|---|---|
| 1（`VCC`） | | `5V`（或 4V–30V 电源） |
| 2（`VOUT`） | | 模拟输入引脚 `A0`（或 ADC 输入） |
| 3（`GND`） | | `GND` |

> [!WARNING]
> 最低电源电压要求：
> LM35 要求最低电源电压 **4.0 V DC**。直接用 3.3V 电源轨为 LM35 供电会在 $+25^\circ\text{C}$ 以上导致读数压缩和非线性误差。原生 2.7V–3.3V 低电压应用请使用 **TMP36**。

## 常见错误

- **用 3.3V 电源轨供电：** 给 `VCC` 供 3.3V 会低于 4.0 V 的最低工作阈值。
- **电源极性接反：** 将 `VCC` 和 `GND` 接反会使 LM35 迅速过热，数秒内烧毁硅片。
- **无负偏置测量零下温度：** 在基本单电源电路（$V_{OUT}$ 以 GND 为参考）中，LM35 无法输出负电压。要测量低于 $0^\circ\text{C}$ 的温度，请从 `VOUT` 到负电源轨连接下拉电阻（或使用两个二极管）。

## 注释

- 在 Arduino Uno 上使用 $1.1\text{ V}$ 内部 ADC 参考电压（$V_{REF} = 1.1\text{ V}$），可将温度分辨率从 $0.488\text{ }^\circ\text{C/count}$ 提高到 $0.107\text{ }^\circ\text{C/count}$。
