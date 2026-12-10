## 概述

**74HC165**（SN74HC165A）是由 Texas Instruments、Nexperia 和 ON Semiconductor 制造的 8 位并行输入/串行输出（PISO）移位寄存器 IC。它包含八个内部 D 型触发器，可同时锁存八个并行数字输入，并通过单条数据线串行移出。

74HC165 可在 **2.0V 至 6.0V DC** 下工作，与 74HC595 移位寄存器正好互补：74HC595 扩展微控制器的*输出*（例如驱动 LED），而 74HC165 扩展微控制器的*输入*（读取按键、DIP 开关或数字传感器），且仅需 3 个微控制器 GPIO 引脚。

## 快速参考

| | |
|---|---|
| **电源电压（`VCC`）** | 2.0 V 至 6.0 V DC |
| **逻辑系列** | 高速 CMOS（74HC）/ TTL 兼容（74HCT） |
| **输入通道** | 8 个并行输入引脚（$A \dots H$ 或 $D_0 \dots D_7$） |
| **串行输出** | 互补输出 $Q_7$（引脚 9）和 $\overline{Q_7}$（引脚 7） |
| **传播延迟** | $VCC = 4.5\text{V}$ 时典型 $15\text{ ns}$ |
| **级联能力** | 通过 `SER` 串行输入引脚可无限菊花链 |
| **封装** | 16 引脚 DIP / SOIC-16 / TSSOP-16 |

## 引脚图（DIP-16 封装）

```
             ┌───┴───┐
       SH/LD 1│ 1   16│ VCC (+2V 至 +6V)
         CLK 2│       │15 CLK INH (GND)
           E 3│       │14 D
           F 4│ 74HC165│13 C
           G 5│       │12 B
           H 6│       │11 A
         /Q7 7│       │10 SER（级联输入）
         GND 8│       │9  Q7（串行数据输出）
             └───────┘
```

| 引脚 | 名称 | 说明 |
|---|---|---|
| 1 | `SH/LD` | 移位 / 并行加载（低 = 锁存 8 个并行输入；高 = 使能串行移位） |
| 2 | `CLK` | 时钟输入（上升沿将数据移向 $Q_7$） |
| 3 | `E` | 并行输入位 E（$D_4$） |
| 4 | `F` | 并行输入位 F（$D_5$） |
| 5 | `G` | 并行输入位 G（$D_6$） |
| 6 | `H` | 并行输入位 H（$D_7$） |
| 7 | `\Q7` | 反相串行数据输出 |
| 8 | `GND` | 地参考（0 V） |
| 9 | `Q7` | 串行数据输出（连接到 MCU MISO / 数据输入） |
| 10 | `SER` | 用于菊花链的串行输入（连接到前一个 74HC165 的 $Q_7$） |
| 11 | `A` | 并行输入位 A（$D_0$） |
| 12 | `B` | 并行输入位 B（$D_1$） |
| 13 | `C` | 并行输入位 C（$D_2$） |
| 14 | `D` | 并行输入位 D（$D_3$） |
| 15 | `CLK INH` | 时钟禁止输入（接 GND 以使能时钟） |
| 16 | `VCC` | 电源电压（+2.0V 至 +6.0V DC） |

## 功能与真值表

| SH/LD | CLK | CLK INH | 模式 / 操作 |
|---|---|---|---|
| 低（$L$） | X | X | **并行加载：** 将输入 $A \dots H$ 锁存到内部寄存器 |
| 高（$H$） | $\uparrow$ | 低（$L$） | **移位：** 在时钟上升沿将位向输出 $Q_7$ 方向移位 |
| 高（$H$） | X | 高（$H$） | **禁止：** 保持时钟状态（不移位） |

## 示例（Arduino 代码——通过 SPI 读取 8 个按键）

```cpp
const int loadPin  = 8;  // SH/LD（引脚 1）
const int clockPin = 9;  // CLK（引脚 2）
const int dataPin  = 10; // Q7（引脚 9）

void setup() {
  pinMode(loadPin, OUTPUT);
  pinMode(clockPin, OUTPUT);
  pinMode(dataPin, INPUT);
  Serial.begin(115200);
}

void loop() {
  // 锁存并行输入（将 SH/LD 拉低脉冲）
  digitalWrite(loadPin, LOW);
  delayMicroseconds(5);
  digitalWrite(loadPin, HIGH);

  // 串行读取 8 位
  byte incomingData = shiftIn(dataPin, clockPin, MSBFIRST);

  Serial.print("8-Button State: 0b");
  Serial.println(incomingData, BIN);
  delay(200);
}
```

## 常见错误

- **让 `CLK INH`（引脚 15）悬空：** 引脚 15 是时钟禁止。若不接地，静电噪声会导致时钟信号被忽略。请将 `CLK INH` 直接接到 **GND**。
- **让未使用的并行输入（$A \dots H$）悬空：** 任何未使用的并行输入引脚都必须通过上拉/下拉电阻接到 $V_{CC}$ 或 GND，以避免位读取不稳定。

## 注释

- **74HC165 与 74HC595：** 74HC165 是并行输入串行输出（读取输入）；74HC595 是串行输入并行输出（驱动输出）。
