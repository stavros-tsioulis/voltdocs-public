## 概述

**MCP3008** 是 Microchip Technology 制造的低成本 10 位模数转换器（ADC）IC。它具有 8 个单端输入通道（可编程为 4 对伪差分输入）、内部逐次逼近寄存器（SAR）架构和 4 线 SPI 串行接口，是 Raspberry Pi 生态教程中读取模拟传感器（如电位器、光敏电阻、热敏电阻和摇杆）的标准推荐器件。

MCP3008 在 5.0 V 电源下采样率高达 **200 kSPS**（2.7 V 时 **75 kSPS**），为模拟信号与数字微处理器之间提供可靠、低功耗的桥梁。

## 快速参考

| | |
|---|---|
| **电源电压（`VDD`）** | 2.7 V 至 5.5 V DC |
| **分辨率** | 10 位（1,024 个离散电平） |
| **输入通道** | 8 个单端或 4 对伪差分 |
| **最大采样率** | 200 kSPS（$V_{DD}=5.0\text{V}$）/ 75 kSPS（$V_{DD}=2.7\text{V}$） |
| **接口** | SPI（模式 0,0 和模式 1,1） |
| **基准电压（`VREF`）** | $0.25\text{ V}$ 至 $V_{DD}$ |
| **活动电源电流** | 典型 $425\ \mu\text{A}$（5V）/ 待机 $500\text{ nA}$ |

## 引脚图（DIP-16 封装）

```pinout
module
```

```
             ┌───┴───┐
       CH0 ──┤ 1   16├─ VDD
       CH1 ──┤ 2   15├─ VREF
       CH2 ──┤ 3   14├─ AGND
       CH3 ──┤ 4   13├─ CLK
       CH4 ──┤ 5   12├─ DOUT
       CH5 ──┤ 6   11├─ DIN
       CH6 ──┤ 7   10├─ CS/SHDN
       CH7 ──┤ 8    9├─ DGND
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1–8 | `CH0`–`CH7` | 模拟输入 | 模拟输入通道 0 至 7 |
| 9 | `DGND` | 电源 | 数字地参考 |
| 10 | `CS/SHDN` | 数字输入 | 低电平有效片选与关断 |
| 11 | `DIN` | 数字输入 | SPI 数据输入（MOSI） |
| 12 | `DOUT` | 数字输出 | SPI 数据输出（MISO） |
| 13 | `CLK` | 数字输入 | SPI 串行时钟 |
| 14 | `AGND` | 电源 | 模拟地参考 |
| 15 | `VREF` | 模拟输入 | 电压基准输入（$0.25\text{ V}$ 至 $V_{DD}$） |
| 16 | `VDD` | 电源 | 电源输入（+2.7 V 至 +5.5 V DC） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 基准电压 | $V_{REF}$ | 0.25 | — | $V_{DD}$ | V | 模拟基准 |
| 积分非线性 | $INL$ | -1 | $\pm 0.5$ | +1 | LSB | $V_{DD} = V_{REF} = 5.0\text{ V}$ |
| 微分非线性 | $DNL$ | -1 | $\pm 0.25$ | +1 | LSB | 无失码 |
| 时钟频率（$V_{DD}=5\text{V}$） | $f_{CLK}$ | 0.01 | — | 3.6 | MHz | 200 kSPS 速率 |
| 时钟频率（$V_{DD}=2.7\text{V}$）| $f_{CLK}$ | 0.01 | — | 1.35 | MHz | 75 kSPS 速率 |

## SPI 命令帧

要读取模拟通道，主机 MCU 将 `CS` 拉低，并通过 SPI（`DIN`）发送 3 个字节：

1. **字节 1：** `0x01`（起始位）。
2. **字节 2：** `0x80` | `(channel << 4)`（`0x80` = 单端模式；位 6–4 指定通道 0–7）。
3. **字节 3：** `0x00`（哑字节，用于时钟输出剩余数据）。

MCP3008 在 `DOUT` 上返回 10 个数据位：

$$ V_{in} = \frac{\text{ADC Reading}}{1023} \times V_{REF} $$

## 接线

| MCP3008 引脚 | → | Raspberry Pi GPIO | Arduino Uno | 说明 |
|---|---|---|---|---|
| 16（`VDD`） | | 3.3V | 5V | 需要 $0.1\ \mu\text{F}$ 旁路电容 |
| 15（`VREF`）| | 3.3V | 5V | 接到 $V_{DD}$ 电源轨 |
| 14（`AGND`）| | GND | GND | 模拟地 |
| 9（`DGND`） | | GND | GND | 数字地 |
| 13（`CLK`） | | GPIO 11（SPI0_SCLK）| D13 | SPI 时钟 |
| 12（`DOUT`）| | GPIO 9（SPI0_MISO） | D12 | SPI MISO |
| 11（`DIN`） | | GPIO 10（SPI0_MOSI）| D11 | SPI MOSI |
| 10（`CS`）   | | GPIO 8（SPI0_CE0）  | D10 | 低电平有效片选 |

## 示例（Raspberry Pi 上的 Python gpiozero）

```python
from gpiozero import MCP3008
from time import sleep

# 读取通道 0 上的模拟电位器
pot = MCP3008(channel=0)

while True:
    print(f"Potentiometer Value: {pot.value:.3f} (Voltage: {pot.value * 3.3:.2f} V)")
    sleep(0.5)
```

## 常见错误

- **与 3.3V Raspberry Pi GPIO 接口时用 5V 给 `VDD` 供电：** 给 `VDD` 供 5V 会使 `DOUT`（MISO）输出 5V 逻辑信号，损坏不耐 5V 的 Raspberry Pi GPIO 引脚。Raspberry Pi 搭建时请用 3.3V 电源轨为 `VDD` 供电。
- **`VREF` 引脚悬空：** 引脚 15 未连接会使 ADC 输出随机波动或固定在 1023。请将 `VREF` 接到 3.3V 或 5V。

## 注释

- **MCP3008 与 MCP3208：** MCP3008 为 10 位（1,024 级）；MCP3208 为 12 位（4,096 级）。两者使用相同的 16 引脚 DIP 外形。
