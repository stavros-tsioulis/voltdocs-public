## 概述

**MCP1700-3302E**（MCP1700-3302E/TO）是 Microchip Technology 制造的超低静态电流 CMOS 正低压差（LDO）线性稳压器。提供 3 引脚通孔 **TO-92** 和表面贴装 **SOT-23 / SOT-89** 封装，提供固定 **$+3.3\text{V}$ DC** 电源轨，最高 **$250\text{ mA}$**，典型待机静态电流仅 **$1.6\ \mu\text{A}$**。

MCP1700 在 $250\text{mA}$ 时典型压差仅 **$178\text{ mV}$**（$100\text{mA}$ 时 $70\text{ mV}$），并使用小型 $1.0\ \mu\text{F}$ 陶瓷 MLCC 电容即可完全稳定，是电池供电 IoT 微控制器（ESP32 深度睡眠、nRF52、ATmega328P、SAMD21、MSP430）的黄金标准，适用于单节锂离子/LiFePO4 电池或 $3\times\text{AA/AAA}$ 碱性电池组，否则标准线性稳压器会在空闲模式下耗尽电池。

## 快速参考

| | |
|---|---|
| **稳压器类型** | 超低静态 CMOS 低压差（LDO）稳压器 |
| **封装** | TO-92（3 引脚通孔）/ SOT-23 / SOT-89 |
| **输出电压（$V_{OUT}$）** | $+3.3\text{ V}$ DC（典型 $\pm 0.4\%$，最大 $\pm 2.0\%$） |
| **输入电压范围（$V_{IN}$）** | $3.5\text{ V}$ 至 $6.0\text{ V}$ DC（绝对最大 $6.5\text{ V}$） |
| **静态接地电流（$I_Q$）** | **典型 $1.6\ \mu\text{A}$**（$-40^\circ\text{C} \dots 125^\circ\text{C}$ 范围内最大 $4.0\ \mu\text{A}$） |
| **压差电压（$V_{DROP}$）** | $250\text{mA}$ 时典型 $178\text{ mV}$ / $100\text{mA}$ 时 $70\text{ mV}$ |
| **最大输出电流（$I_{OUT}$）** | 连续 $250\text{ mA}$（峰值电流限制 $350\text{ mA}$） |
| **输出电容稳定性** | 使用标准 $1.0\ \mu\text{F}$ 陶瓷电容即可稳定 |

## 引脚（TO-92 封装）

观察 TO-92 封装**平坦正面**、引线朝下：

```
        ┌─────────┐
        │  TO-92  │
        │ MCP1700 │
        │ -3302E  │
        └─┬───┬───┬─┘
          1   2   3
         GND VIN VOUT
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `GND` | 接地 | 公共系统地参考（$0\text{ V}$） |
| 2 | `VIN` | 功率输入 | 电池/直流输入（$+3.5\text{ V}$ 至 $+6.0\text{ V}$） |
| 3 | `VOUT` | 功率输出 | 稳压 $+3.3\text{ V}$ DC 输出（需要至少 $1.0\ \mu\text{F}$ 陶瓷电容） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 输出电压（$25^\circ\text{C}$） | $V_{OUT}$ | 3.234 | 3.300 | 3.366 | V | $V_{IN} = 4.3\text{V}, I_L = 100\ \mu\text{A}$ |
| 输出电压（全温度） | $V_{OUT}$ | 3.201 | 3.300 | 3.399 | V | $-40^\circ\text{C} \le T_J \le +125^\circ\text{C}$ |
| 工作输入电压 | $V_{IN}$ | 3.5 | — | 6.0 | V | 正常工作 |
| 静态电流 | $I_Q$ | — | 1.6 | 4.0 | µA | $I_L = 0\text{mA}, V_{IN} = 4.3\text{V}$ |
| 压差电压（$250\text{mA}$） | $V_{DROP}$ | — | 178 | 350 | mV | $I_L = 250\text{mA}$ |
| 压差电压（$100\text{mA}$） | $V_{DROP}$ | — | 70 | 150 | mV | $I_L = 100\text{mA}$ |
| 线性调整率 | $\Delta V_{OUT}$ | — | 0.05 | 0.20 | %/V | $3.5\text{V} \le V_{IN} \le 6.0\text{V}, I_L = 100\ \mu\text{A}$ |
| 负载调整率 | $\Delta V_{OUT}$ | — | 0.5 | 1.5 | % | $I_L = 1.0\text{mA} \dots 250\text{mA}$ |
| 短路电流 | $I_{SC}$ | — | 350 | — | mA | $V_{OUT} = 0\text{V}$ |

## 典型应用电路

```
  Li-Ion Battery (3.7V - 4.2V) or 3x AA Cells (4.5V)
           │
           ├───[ C_IN: 1.0µF Ceramic MLCC ]───┐
           │                                  │
       [Pin 2: VIN]                           │
      MCP1700-3302E                           │
       [Pin 1: GND] ──────────────────────────┼─── Common System GND
       [Pin 3: VOUT]                          │
           │                                  │
           ├───[ C_OUT: 1.0µF Ceramic MLCC ]──┘
           │
  Regulated +3.3V DC (Ultra-low quiescent standby for battery IoT MCUs)
```

## 电池寿命比较

| 稳压器 | 静态电流（$I_Q$） | 电池寿命（1000mAh 电池空闲） |
|---|---|---|
| **AMS1117-3.3** | $5000\ \mu\text{A}$（$5\text{ mA}$） | $\approx 200\text{ Hours}$（8 天） |
| **LP2950-3.3** | $75\ \mu\text{A}$ | $\approx 13,300\text{ Hours}$（1.5 年） |
| **MCP1700-3.3** | **$1.6\ \mu\text{A}$** | **$\approx 625,000\text{ Hours}$（71 年）** |

## 常见错误

- **超过 6.0V 输入限制：** MCP1700 的绝对最大输入额定值为 **$6.5\text{V}$**。直接连接 $9\text{V}$ 电池或 $12\text{V}$ 适配器会立即损坏芯片。
- **与 LP2950 / 78L05 的引脚差异：**
  - **MCP1700：** 引脚 1 = `GND`，引脚 2 = `VIN`，引脚 3 = `VOUT`
  - **LP2950：** 引脚 1 = `VOUT`，引脚 2 = `GND`，引脚 3 = `VIN`
  *插入面包板或 PCB 前务必再次检查引脚顺序。*

## 注意事项

- **后缀指南：** `3302E` 表示 $+3.3\text{V}$ 输出、扩展温度（$-40^\circ\text{C} \dots 125^\circ\text{C}$）；`/TO` 表示通孔 TO-92 封装。
