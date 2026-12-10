## 概述

**ULN2003A**（以及 16 引脚 DIP 的 **ULN2003**）是一款 7 通道 NPN 达林顿晶体管阵列 IC，由 Texas Instruments、STMicroelectronics 和 ON Semiconductor 生产。它几乎出现在每个 Arduino 和 Raspberry Pi 入门套件中（通常预装在带有 4 个 LED 指示灯的小型转接板上，用于驱动 5V 28BYJ-48 单极步进电机），为继电器、电磁铁、直流电机和高压显示器充当大电流低边开关驱动。

ULN2003A 每通道可灌入最高 **$500\text{ mA}$**（峰值 $600\text{ mA}$），耐压最高 **$50\text{V}$ DC**，并在每个输入通道上集成了 $2.7\ \text{k}\Omega$ 串联基极电阻（可直接连接 5V TTL 和 3.3V CMOS 微控制器），同时在引脚 9（`COM`）上提供**共用的续流飞轮钳位二极管**。

## 快速参考

| | |
|---|---|
| **驱动器架构** | 7 对独立 NPN 达林顿晶体管 |
| **封装** | 16 引脚 DIP / SOIC-16 / 28BYJ-48 步进电机驱动 PCB |
| **输出击穿电压（$V_{CE}$）**| 最大 $50\text{ V}$ |
| **连续集电极电流（$I_C$）**| 每通道 $500\text{ mA}$（可并联以获得更大电流） |
| **输入基极电阻** | 内部 $2.7\ \text{k}\Omega$ 串联电阻（5V TTL/CMOS 直接驱动） |
| **集成续流保护** | 7 个共阴极钳位二极管，连接到引脚 9（`COM`） |
| **输出饱和电压（$V_{CE(sat)}$）**| 在 $I_C = 200\text{ mA}, I_B = 350\ \mu\text{A}$ 时典型 $1.1\text{ V}$ |

## 引脚（DIP-16 封装）

```pinout ic
```

```
             ┌───┴───┐
        IN 1 ─┤ 1  16 ├─ OUT 1
        IN 2 ─┤ 2  15 ├─ OUT 2
        IN 3 ─┤ 3  14 ├─ OUT 3
        IN 4 ─┤ 4  13 ├─ OUT 4
        IN 5 ─┤ 5  12 ├─ OUT 5
        IN 6 ─┤ 6  11 ├─ OUT 6
        IN 7 ─┤ 7  10 ├─ OUT 7
         GND ─┤ 8   9 ├─ COM (Common Flyback Diode Catch)
             └───────┘
```

| 引脚 | 名称 | 说明 |
|---|---|---|
| 1–7 | `IN 1` – `IN 7` | 通道 1–7 输入控制引脚（高电平 = 导通，低电平 = 关断） |
| 8 | `GND` | 公共地参考（0 V） |
| 9 | `COM` | 共阴极钳位二极管连接端（连接到 $+V_{LOAD}$） |
| 10–16 | `OUT 7` – `OUT 1` | 开集电极输出通道（低边开关到 GND） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 集电极-发射极电压 | $V_{CE}$ | — | — | 50 | V | $I_C = 500\text{mA}$ |
| 输入电压 | $V_I$ | — | 5.0 | 30 | V | 直流输入 |
| 连续集电极电流| $I_C$ | — | — | 500 | mA | 单通道工作 |
| 峰值集电极电流 | $I_{CP}$ | — | — | 600 | mA | 短占空比脉冲 |
| 钳位二极管反向电压| $V_R$ | — | — | 50 | V | 共用钳位二极管 |
| 钳位二极管正向电流| $I_F$ | — | — | 500 | mA | 单二极管正向 |

## 内部通道原理与感性负载钳位逻辑

7 个通道中的每一个都由两级 NPN 达林顿对构成：

```
  IN (Pin 1) ─── [2.7kΩ] ───┬─── [Collector Base] ─── Open-Collector OUT (Pin 16)
                             │                                 │
                            [NPN 1]                            │
                             │                            [10kΩ Resistor]
                             ├─── [Base NPN 2]                 │
                             │                                 │
                            [NPN 2] ───────────────────────────┴─── [COM Pin 9 Flyback Catch]
                             │
                            GND (Pin 8)
```

## 接线（28BYJ-48 步进电机驱动板）

| ULN2003 模块引脚 | → | Arduino / MCU | 电机 / 负载 | 备注 |
|---|---|---|---|---|
| `IN1` | | 数字 D8 | | 驱动 A 相 |
| `IN2` | | 数字 D9 | | 驱动 B 相 |
| `IN3` | | 数字 D10 | | 驱动 C 相 |
| `IN4` | | 数字 D11 | | 驱动 D 相 |
| `GND` | | GND | GND | 系统地 |
| `VCC` / `+` | | 5V / 12V DC | 5V 28BYJ-48 电机 | 电源轨（同时为 `COM` 引脚 9 供电） |

## 示例（Arduino Stepper 库代码）

```cpp
#include <Stepper.h>

// 28BYJ-48 5V 步进电机每转 2048 步
const int stepsPerRevolution = 2048;

// 在引脚 8、10、9、11 上初始化 Stepper 库（注意 10 和 9 的顺序）
Stepper myStepper(stepsPerRevolution, 8, 10, 9, 11);

void setup() {
  myStepper.setSpeed(10); // 10 RPM
  Serial.begin(9600);
  Serial.println("28BYJ-48 Stepper Motor Test with ULN2003");
}

void loop() {
  Serial.println("Clockwise rotation...");
  myStepper.step(stepsPerRevolution);
  delay(1000);

  Serial.println("Counter-clockwise rotation...");
  myStepper.step(-stepsPerRevolution);
  delay(1000);
}
```

## 常见错误

- **驱动继电器/电磁铁时忘记将引脚 9（`COM`）接到 $+V_{LOAD}$：** 引脚 9 将内部续流二极管跨接在输出通道上。引脚 9 悬空会让感性反电动势尖峰损坏输出达林顿晶体管。
- **超出 IC 总耗散限制：** 虽然单个通道可灌入 $500\text{ mA}$，但同时以 500mA 驱动全部 7 个通道会超出 DIP-16 封装 $1.5\text{W}$ 的总耗散限制。请将所有工作通道的连续总电流限制在 $\le 1.5\text{A}$。

## 备注

- **ULN2003A 与 ULN2803A 与 L293D：** ULN2003A 有 7 个通道（兼容 5V TTL）；ULN2803A 有 8 个通道；L293D 有 4 个半 H 桥推挽输出，用于双向电机控制。
