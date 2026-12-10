## 概述

**ADP1613**（ADP1613ARMZ-R7）是 Analog Devices 制造的升压（boost）DC-DC 转换器 IC。它采用超小型 **8 引脚 MSOP 外壳**，集成 **2.0A 功率开关**，可从单 **$2.5\text{V} \dots 5.5\text{V}$** 直流电源或 5V USB 电源轨产生最高 **$20\text{ Volts}$** 的输出电压。

ADP1613 以引脚可编程的 **650 kHz 或 1.3 MHz** 可选开关频率工作，允许使用微型表面贴装电感和陶瓷电容。它广泛用于 LCD 偏置电源、传感器电源轨生成（从 3.3V/5V 产生 $12\text{V} / 15\text{V}$）和便携式仪器。

## 快速参考

| | |
|---|---|
| **输入电压（`VIN`）** | 2.5 V 至 5.5 V DC |
| **输出电压范围** | 可调至最高 $20.0\text{ V}$ DC |
| **内部功率开关** | $2.0\text{ A}$ 连续开关电流限值 |
| **开关频率** | 引脚可选 $650\text{ kHz}$（`FREQ` = GND）或 $1.3\text{ MHz}$（`FREQ` = VIN） |
| **反馈参考电压** | $1.235\text{ V}$ 参考 |
| **静态电流** | 工作 $2.2\text{ mA}$（关断时 $< 1\ \mu\text{A}$） |
| **封装** | 8 引脚 MSOP |

## 引脚图（MSOP-8 封装）

```pinout
ic
```

```
             ┌───┴───┐
        COMP 1│ 1   8 │ SS (软启动)
          FB 2│       │ 7 FREQ (频率选择)
          EN 3│ADP1613│ 6 VIN (+2.5V 至 +5.5V)
         GND 4│       │ 5 SW (开关输出 20V)
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `COMP` | 输入 | 补偿网络输入（将串联 RC 网络连接到 GND） |
| 2 | `FB` | 输入 | 反馈电压检测输入（对 GND 的 $1.235\text{V}$ 参考） |
| 3 | `EN` | 输入 | 高电平有效使能输入（高 = 使能；低 = 关断 $< 1\mu\text{A}$） |
| 4 | `GND` | 电源 | 接地参考（0 V） |
| 5 | `SW` | 输出 | 内部 2.0A 功率开关漏极输出 |
| 6 | `VIN` | 电源 | 主电源输入（+2.5 V 至 +5.5 V）；在 IC 附近旁路到 GND |
| 7 | `FREQ` | 输入 | 频率选择（GND = 650 kHz；VIN = 1.3 MHz） |
| 8 | `SS` | 输入 | 软启动定时电容输入；到地电容减慢输出上升 |

MSOP-8 引脚顺序请参见 [Analog Devices ADP1613 引脚功能表](https://www.analog.com/media/en/technical-documentation/data-sheets/ADP1612_1613.pdf)。

## 输出电压公式

$$ V_{OUT} = 1.235\text{V} \times \left(1 + \frac{R_1}{R_2}\right) $$

其中 $R_1$ 连接在 $V_{OUT}$ 与 `FB` 之间，$R_2$ 连接在 `FB` 与 `GND` 之间。

## 常见错误

- **频率选择：** 引脚 7 悬空时默认 650 kHz。将 `FREQ` 连接到 GND 以定义 650 kHz，或连接到 `VIN` 以使用 1.3 MHz。
- **没有低 ESR 陶瓷输入/输出电容工作：** 在 `VIN` 和 `VOUT` 引脚处直接使用 $10\ \mu\text{F} \dots 22\ \mu\text{F}$ X5R 或 X7R 陶瓷电容。

## 注释

- **ADP1613 与 ADP1612：** ADP1613 具有 2.0A 开关；ADP1612 是相同 MSOP-8 封装中的较低电流 1.4A 开关版本。
