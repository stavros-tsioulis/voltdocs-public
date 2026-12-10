## 概述

**MIC29302WU**（MIC29302）是 Microchip Technology（原 Micrel Semiconductor）制造的 3A 大电流、超低压差（LDO）可调线性稳压器。采用表面贴装 **TO-263-5（D2PAK）** 封装（或通孔 TO-220-5 作为 MIC29302WT），提供从 **$1.24\text{V}$ 到 $26\text{V}$** 的干净可调输出电压，满载 $3.0\text{A}$ 时典型压差仅 **$370\text{ mV}$**（$1.5\text{A}$ 时 $250\text{ mV}$）。

MIC29302 使用 Micrel 专有 Super βeta PNP 工艺，提供大输出电流，而没有 LM317 或 LM7805 等经典稳压器严重的 $1.5\text{V} \dots 2.5\text{V}$ 压差损失。它具有 TTL 兼容 `ENABLE` 控制引脚，可实现零电流关断、反接电池保护和热限制，广泛用于大功率 FPGA/SDR 内核电源、蜂窝/GSM 调制解调器电源轨（需要高脉冲 2A–3A 电流且电压跌落最小）、SMPS 后置稳压器和大电流电池充电器。

## 快速参考

| | |
|---|---|
| **稳压器类型** | 大电流低压差（LDO）可调稳压器 |
| **封装** | TO-263-5（D2PAK SMD）/ TO-220-5（MIC29302WT） |
| **可调输出电压（$V_{OUT}$）** | $+1.24\text{ V}$ 至 $+26.0\text{ V}$ DC |
| **基准电压（$V_{REF}$）** | $1.240\text{ V}$（初始容差 $\pm 1\%$） |
| **最大输出电流（$I_{OUT}$）** | 连续 $3.0\text{ A}$ |
| **压差电压（$V_{DROP}$）** | $3.0\text{A}$ 时典型 $370\text{ mV}$（最大 $600\text{ mV}$）/ $100\text{mA}$ 时 $60\text{ mV}$ |
| **工作输入电压（$V_{IN}$）** | $2.0\text{ V}$ 至 $26.0\text{ V}$（可承受 $+60\text{V}$ 瞬态） |
| **控制特性** | 逻辑电平 `ENABLE` 引脚（高电平有效，关断时 $< 1\ \mu\text{A}$） |

## 引脚（TO-263-5 封装）

从正面观察封装、引脚朝下：

```
        ┌──────────────┐
        │   TO-263-5   │
        │  MIC29302WU  │
        └─┬──┬───┬──┬──┘
          1  2   3  4  5
         EN VIN GND VOUT ADJ
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `ENABLE` | 数字输入 | 逻辑电平使能控制（高电平有效 $\ge 2.4\text{V}$，低电平 $\le 0.8\text{V}$ 关断）。未使用时接至 `VIN`。 |
| 2 | `INPUT`（`VIN`） | 功率输入 | 未稳压直流输入（$+2.0\text{ V}$ 至 $+26.0\text{ V}$） |
| 3 / 散热片 | `GROUND`（`GND`） | 接地 | 公共电路地和散热焊盘 |
| 4 | `OUTPUT`（`VOUT`） | 功率输出 | 稳压直流输出（需要 $\ge 10\ \mu\text{F}$ 输出电容） |
| 5 | `ADJUST`（`ADJ`） | 模拟输入 | 电压反馈节点（由外部除法器设定 $1.240\text{V}$ 基准） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 基准电压（$25^\circ\text{C}$） | $V_{REF}$ | 1.228 | 1.240 | 1.252 | V | $I_L = 10\text{mA}$（$\pm 1\%$） |
| 基准电压（全温度） | $V_{REF}$ | 1.215 | 1.240 | 1.265 | V | $-40^\circ\text{C} \le T_J \le +125^\circ\text{C}$ |
| 压差电压（$3.0\text{A}$） | $V_{DROP}$ | — | 370 | 600 | mV | $\Delta V_{OUT} = 100\text{mV}, I_L = 3.0\text{A}$ |
| 压差电压（$1.5\text{A}$） | $V_{DROP}$ | — | 250 | 450 | mV | $I_L = 1.5\text{A}$ |
| 接地电流（$I_{OUT} = 3\text{A}$） | $I_{GND}$ | — | 60 | 100 | mA | $V_{IN} = V_{OUT} + 1\text{V}, I_L = 3\text{A}$ |
| 关断电源电流 | $I_{SD}$ | — | 0.05 | 10 | µA | $V_{ENABLE} \le 0.4\text{V}, V_{IN} = 26\text{V}$ |
| 电流限制 | $I_{CL}$ | 3.5 | 4.5 | — | A | $V_{OUT} = 0\text{V}$ |

## 电压设定计算

输出电压由 `VOUT`、`ADJUST` 和 `GND` 之间的两电阻分压器配置：

$$ V_{OUT} = V_{REF} \times \left(1 + \frac{R_1}{R_2}\right) = 1.240\text{V} \times \left(1 + \frac{R_1}{R_2}\right) $$

- 设定 $R_2 \approx 10\text{ k}\Omega$（使分压器电流约为 $124\ \mu\text{A}$，最小化偏置电流误差）。
- **对于 $V_{OUT} = 3.3\text{V}$：** $R_2 = 10\text{ k}\Omega \implies R_1 = 16.6\text{ k}\Omega$（使用标准 $16.5\text{ k}\Omega$ 1%）。
- **对于 $V_{OUT} = 5.0\text{V}$：** $R_2 = 10\text{ k}\Omega \implies R_1 = 30.3\text{ k}\Omega$（使用标准 $30.1\text{ k}\Omega$ 1%）。

## 典型应用电路

```
  Unregulated DC In (e.g. 5V or 12V)
           │
           ├───[ C_IN: 10µF Tantalum/Electrolytic ]───┐
           │                                          │
       [Pin 2: INPUT]                                 │
      MIC29302WU                                      │
  MCU ─[Pin 1: ENABLE]                                │
       [Pin 3: GROUND] ───────────────────────────────┼─── Common System GND
       [Pin 4: OUTPUT] ────┬──────────────────────────┤
           │               │                          │
           │             [ R1: 16.5kΩ ]               │
           │               │                          │
           │               ├──► [Pin 5: ADJUST]       │
           │               │                          │
           │             [ R2: 10kΩ ]                 │
           │               │                          │
           ├───[ C_OUT: 22µF - 47µF (ESR > 0.05Ω) ]───┘
           │
  Regulated +3.3V DC Output (Up to 3.0A High-Current Rail)
```

## 电容稳定性要求

- **输出电容：** MIC29302 需要在 `OUTPUT` 和 `GROUND` 之间使用 **$\ge 10\ \mu\text{F}$** 的输出电容（建议 $22\ \mu\text{F} \dots 47\ \mu\text{F}$）。
- **ESR 考虑：** ESR 必须在 **$0.05\ \Omega$ 和 $2.0\ \Omega$** 之间。如果使用陶瓷 MLCC 输出电容，请添加一个小 $0.22\ \Omega$ 串联电阻以确保 LDO 控制环路相位裕度稳定。

## 常见错误

- **让 `ENABLE` 引脚悬空：** `ENABLE` 引脚具有内部高阻抗。保持断开可能导致不稳定的关断/启动行为。常开工作时直接接至 `INPUT`（`VIN`）。
- **忽视 3A 时的 PCB 散热：** 在 $3\text{A}$ 负载、$1.5\text{V}$ 压降（$V_{IN} - V_{OUT}$）下，功耗为 $4.5\text{ Watts}$。确保 TO-263 散热片连接足够的 PCB 铜箔接地平面面积。

## 注意事项

- **后缀标识：** “WU”表示 TO-263-5（D2PAK）表面贴装；“WT”表示 TO-220-5 通孔封装。
