## 概述

**IRF520 MOSFET 驱动模块**是一款广泛使用的功率开关转接板，常见于 Arduino 入门套件（Elegoo、SunFounder、Keyes）。它使 3.3V 或 5V 微控制器能够通过单个数字 PWM 信号引脚控制大功率直流负载，例如 12V LED 灯带、24V 电磁阀、直流电机、帕尔贴制冷片和加热元件。

该模块集成了 TO-220 封装的 **IRF520 N 沟道功率 MOSFET**、板载栅极驱动支持元件、电源状态 LED，以及两个 2 引脚螺钉接线端子（一个用于外部负载电源输入，另一个用于负载输出连接）。

## 快速参考

| | |
|---|---|
| **控制信号电压（`SIG`）** | 3.3 V 至 5.0 V DC（微控制器 GPIO 逻辑电平） |
| **输出负载电压（`VIN`）** | 0.0 V 至 24.0 V DC |
| **最大连续负载电流** | 最高 $1.0\text{ A}$（不带散热器）/ 最高 $5.0\text{ A}$（带散热器） |
| **开关类型** | 低边 N 沟道 MOSFET 开关（将负载负极灌入 GND） |
| **PWM 频率范围** | 0 Hz 至 20 kHz PWM 调速 |
| **连接器** | 3 引脚 0.1" 逻辑排针 + 2 个螺钉接线端子 |

## 模块接口与端子布局

```pinout
module
```

```
         Logic Header Pinout          Screw Terminal Block
            ┌─────────┐                ┌─────────────────┐
        SIG │ 1   (o) │                │ VIN (+)  GND (-)│ Power Supply Input (0-24V)
        VCC │ 2   (o) │                ├─────────────────┤
        GND │ 3   (o) │                │ V+  (+)  V-  (-)│ Load Output Connection
            └─────────┘                └─────────────────┘
```

### 3 引脚逻辑排针

| 引脚标记 | 名称 | 类型 | 说明 |
|---|---|---|---|
| `SIG` | 数字信号 | 数字输入 | 微控制器 GPIO 引脚（3.3V / 5V PWM 逻辑输入） |
| `VCC` | 电源（可选）| 电源 | 辅助电源连接（NC 或 5V 电源轨） |
| `GND` | 地 | 电源 | 微控制器地参考（0 V） |

### 螺钉接线端子

| 端子标记 | 功能 | 说明 |
|---|---|---|
| `VIN`（`+` / `-`） | 外部电源输入 | 连接外部直流电源（$0\text{V}$ 至 $24\text{V}$ DC） |
| `V+` / `V-` | 负载输出 | 连接负载设备（直流电机、LED 灯带、电磁阀） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 信号电压 | $V_{SIG}$ | 3.3 | 5.0 | 5.5 | V | MCU 逻辑高电平 |
| 负载电压范围 | $V_{LOAD}$| 0.0 | 12.0 | 24.0 | V | 外部电源电压 |
| 连续负载电流（无散热）| $I_{load1}$| — | 1.0 | 1.5 | A | $V_{SIG} = 5.0\text{V}$，无散热器 |
| 最大负载电流（带散热） | $I_{load2}$| — | 3.5 | 5.0 | A | $V_{SIG} = 5.0\text{V}$，铝制散热器 |
| 峰值脉冲漏极电流 | $I_{DM}$ | — | — | 9.2 | A | $<300\ \mu\text{s}$ 脉冲 |
| 5V 栅极下的静态 $R_{DS(on)}$ | $R_{DS}$ | — | 0.27 | 0.40 | Ω | $V_{GS} = 5.0\text{V}$ |
| 模块重量 | $W$ | — | 10.0 | — | g | 带端子的 PCB |

## 内部电路原理

```
  SIG ────[ 1kΩ ]────┬─── Gate (IRF520)
                     │
                  [10kΩ] (Pull-Down to GND)
                     │
  GND ───────────────┴─── Source (IRF520) ────── VIN (-) Ground
                               │
                             Drain (IRF520) ──── V- Output Terminal
```

- 当 `SIG` 为高电平（$5\text{V}$）时，IRF520 导通，将端子 `V-` 拉低至 `GND`，从而为所连接的负载构成完整回路。
- 端子 `V+` 通过 PCB 走线直接连接到 `VIN (+)`。

## 接线（12V LED 灯带 / 直流电机控制）

| 模块连接 | → | 目标设备 | 备注 |
|---|---|---|---|
| 排针 `SIG` | | Arduino 数字引脚 D3（PWM） | PWM 调光 / 调速引脚 |
| 排针 `GND` | | Arduino GND | 共用公共地 |
| 端子 `VIN (+)`| | +12V 电源正极 | 外部负载电源 |
| 端子 `VIN (-)`| | +12V 电源负极 | 外部负载地 |
| 端子 `V+` | | LED 灯带正极 / 电机红线 | 电源输出端子 |
| 端子 `V-` | | LED 灯带负极 / 电机黑线| 开关地输出端子 |

## 示例（Arduino analogWrite PWM 调速）

```cpp
const int mosfetSigPin = 3; // PWM output pin

void setup() {
  pinMode(mosfetSigPin, OUTPUT);
}

void loop() {
  // 将 PWM 亮度/速度从 0% 逐渐升至 100%
  for (int pwmVal = 0; pwmVal <= 255; pwmVal += 5) {
    analogWrite(mosfetSigPin, pwmVal);
    delay(30);
  }

  delay(1000);

  // 逐渐降低
  for (int pwmVal = 255; pwmVal >= 0; pwmVal -= 5) {
    analogWrite(mosfetSigPin, pwmVal);
    delay(30);
  }

  delay(1000);
}
```

## 常见错误

- **不带散热器持续抽取 $>1.5\text{A}$：** 由于板载 IRF520 是标准栅极 MOSFET（$5\text{V}$ 栅极驱动下 $R_{DS(on)} \approx 0.27\ \Omega$），在 $>1.5\text{A}$ 时会在 TO-220 散热片上耗散 $>0.6\text{ Watts}$ 的热量。电流 $>1.5\text{A}$ 时请加装铝制散热器。
- **试图切换交流市电：** IRF520 是仅适用于直流的 N 沟道 MOSFET。试图切换 120V/230V 交流市电会损坏模块。交流负载请使用继电器模块或 SSR。

## 注意事项

- **IRF520 模块与继电器模块的对比：** IRF520 模块支持快速 PWM 调速/调光，且没有机械咔嗒声；继电器支持交流负载，但无法进行快速 PWM。
