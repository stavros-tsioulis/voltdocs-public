## 概述

**74HC595** 是由 Texas Instruments、Nexperia 和 STMicroelectronics 生产的 8 位串入并出移位寄存器，带有存储寄存器和三态输出。它可让微控制器把 3 个数字输出引脚扩展为 8 个（级联后可更多）独立的数字输出。

74HC595 内部包含一个 8 位 D 型移位寄存器，驱动一个 8 位 D 型存储（锁存）寄存器；锁存脉冲到来时并行输出（$Q_A$–$Q_H$）同时更新，避免串行移位过程中出现闪烁。它是电子学教学中的基础器件，广泛用于在 Arduino 和 Raspberry Pi 上驱动 LED 灯条、七段数码管、继电器阵列和点阵显示屏。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.0 V 至 6.0 V DC（标称 5.0 V） |
| **逻辑系列** | 高速 CMOS（74HC 系列） |
| **输出通道** | 8 路并行输出（$Q_A$ 至 $Q_H$）+ 1 路串行级联输出（$Q_H'$） |
| **最大输出电流** | 每引脚 $\pm 35\text{ mA}$（电源连续总电流 $\pm 70\text{ mA}$） |
| **最大时钟频率** | 25 MHz（在 4.5 V / 5.0 V 下） |
| **控制接口** | 3 个数字引脚：数据（`SER`）、移位时钟（`SRCLK`）、锁存时钟（`RCLK`） |

## 引脚图（DIP-16 封装）

```pinout
module
```

```
             ┌───┴───┐
         QB ─┤ 1   16├─ VCC
         QC ─┤ 2   15├─ QA
         QD ─┤ 3   14├─ SER (DS)
         QE ─┤ 4   13├─ OE (Output Enable)
         QF ─┤ 5   12├─ RCLK (Latch)
         QG ─┤ 6   11├─ SRCLK (Clock)
         QH ─┤ 7   10├─ SRCLR (Reset)
        GND ─┤ 8    9├─ QH' (Cascade Out)
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1–7、15 | $Q_B$–$Q_H$、$Q_A$ | 输出 | 并行数据输出 0 至 7（$Q_A$ 为第 0 位，$Q_H$ 为第 7 位） |
| 8 | `GND` | 电源 | 接地参考（0 V） |
| 9 | $Q_H'$ | 输出 | 串行数据输出，用于级联到下一片移位寄存器 |
| 10 | `SRCLR` | 输入 | 低电平有效的移位寄存器清零端（正常工作时接 $V_{CC}$） |
| 11 | `SRCLK` | 输入 | 移位寄存器时钟输入（上升沿移入数据） |
| 12 | `RCLK` | 输入 | 存储寄存器（锁存）时钟输入（上升沿更新并行输出） |
| 13 | `OE` | 输入 | 低电平有效的输出使能端（接 `GND` 使能输出） |
| 14 | `SER` / `DS` | 输入 | 串行数据输入 |
| 16 | `VCC` | 电源 | 电源输入（+2.0 V 至 +6.0 V DC） |

## 技术规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.0 | 5.0 | 6.0 | V | DC |
| 高电平输入 | $V_{IH}$ | 3.15 | 5.0 | $V_{CC}$ | V | $V_{CC} = 4.5\text{ V}$ |
| 低电平输入 | $V_{IL}$ | 0 | 0 | 1.35 | V | $V_{CC} = 4.5\text{ V}$ |
| 输出拉/灌电流 | $I_{out}$ | -35 | — | +35 | mA | 每个单独输出引脚 |
| 电源总电流 | $I_{CC}$ | -70 | — | +70 | mA | 流经 $V_{CC}$ / `GND` 的最大总电流 |
| 移位频率 | $f_{MAX}$ | — | 30 | 25 | MHz | $V_{CC} = 4.5\text{ V}$ |
| 传播延迟 | $t_{pd}$ | — | 15 | 30 | ns | 4.5 V 下 `SRCLK` 到 $Q_H'$ |

## 工作原理与级联

1. **串行移位：** `SRCLK`（移位寄存器时钟）每出现一个上升沿，`SER`（串行数据）上的逻辑状态就被移入第 0 位，之前的所有位右移一位（$Q_0 \to Q_1 \dots Q_6 \to Q_7$）。
2. **锁存传输：** `RCLK`（寄存器时钟 / 锁存）出现上升沿时，内部移位寄存器中的 8 位数据被复制到输出存储寄存器，同时更新引脚 $Q_A$–$Q_H$。
3. **级联：** 将第 1 片的 $Q_H'$（引脚 9）接到第 2 片的 `SER`（引脚 14），并让所有芯片共用 `SRCLK` 和 `RCLK`。发送 16 个时钟脉冲即可无缝地把数据移过两片 IC。

## 接线

| 74HC595 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| 16（`VCC`） | | 5V | 3.3V | 需要 $0.1\ \mu\text{F}$ 去耦电容 |
| 8（`GND`）  | | GND | GND | 系统地 |
| 10（`SRCLR`）| | 5V / $V_{CC}$ | 3.3V | **接高电平**以关闭自动清零 |
| 13（`OE`）   | | GND | GND | **接低电平**以使能输出 |
| 14（`SER`）  | | 数字口 D11（数据引脚） | GPIO 23 | 串行数据 |
| 12（`RCLK`） | | 数字口 D8（锁存引脚）| GPIO 5 | 存储寄存器锁存时钟 |
| 11（`SRCLK`）| | 数字口 D13（时钟引脚）| GPIO 18 | 移位寄存器时钟 |

## 示例

```cpp
const int dataPin = 11;   // SER (Pin 14)
const int latchPin = 8;   // RCLK (Pin 12)
const int clockPin = 13;  // SRCLK (Pin 11)

void setup() {
  pinMode(latchPin, OUTPUT);
  pinMode(clockPin, OUTPUT);
  pinMode(dataPin, OUTPUT);
}

void loop() {
  // Light LEDs one by one in a binary counter pattern
  for (int numberToDisplay = 0; numberToDisplay < 256; numberToDisplay++) {
    digitalWrite(latchPin, LOW);
    shiftOut(dataPin, clockPin, MSBFIRST, numberToDisplay);
    digitalWrite(latchPin, HIGH);
    delay(100);
  }
}
```

## 常见错误

- **让 `SRCLR`（引脚 10）悬空：** 若未连接，静电噪声会触发内部清零，使所有输出随机变为 0。请将引脚 10 接到 $V_{CC}$。
- **让 `OE`（引脚 13）悬空：** 若未连接，输出会进入高阻三态模式。请将引脚 13 接到 `GND`。
- **超过芯片总电流 $70\text{ mA}$：** 以每个 $20\text{ mA}$ 驱动 8 个 LED 会消耗 $160\text{ mA}$，超出 $V_{CC}$ 封装限制 $70\text{ mA}$ 并损坏 IC。请使用限流电阻（5V 下每个 LED 配 $\ge 220\ \Omega$）。

## 备注

- **74HC595 与 TPIC6B595：** TPIC6B595 是功率 MOSFET 变体，每通道在 50V 下可灌入高达 $150\text{ mA}$ 的电流，适用于大电流电磁阀/继电器负载。
