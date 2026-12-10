## 概述

**MSP430G2553** 是 16 位低功耗微控制器，具有 16 KB Flash、512 B RAM、两个 Timer_A 模块、八通道 10 位 ADC、一个比较器，以及用于 UART、SPI 和 I²C 的 USCI 外设。其数字控制振荡器可运行至 16 MHz，20 引脚版本暴露 16 个 GPIO 引脚。该器件工作于 1.8–3.6 V。

## 快速参考

| 参数 | 数值 |
|---|---|
| 所示封装 | 20 引脚 PDIP（`IN20`）或 TSSOP（`IPW20`），俯视图 |
| 内核 / 最大时钟 | 16 位 MSP430 / 16 MHz |
| Flash / RAM | 16 KB / 512 B |
| 电源 | 1.8–3.6 V |
| ADC | 10 位，最高 200 ksps，A0–A7 |
| 定时器 | 两个 16 位 Timer_A 模块，各三个捕获/比较通道 |
| 串行接口 | USCI_A0 UART/SPI；USCI_B0 SPI/I²C |
| 编程 | `RST/SBWTDIO` 和 `TEST/SBWTCK` 上的 Spy-Bi-Wire |

## 引脚图（20 引脚 PDIP/TSSOP，俯视图）

```text
              ┌──────────────────┐
       DVCC   │ 1             20 │ DVSS
       P1.0   │ 2             19 │ XIN/P2.6
       P1.1   │ 3             18 │ XOUT/P2.7
       P1.2   │ 4             17 │ TEST/SBWTCK
       P1.3   │ 5             16 │ RST/NMI/SBWTDIO
       P1.4   │ 6             15 │ P1.7
       P1.5   │ 7             14 │ P1.6
       P2.0   │ 8             13 │ P2.5
       P2.1   │ 9             12 │ P2.4
       P2.2   │10             11 │ P2.3
              └──────────────────┘
```

| 引脚 | 信号 | 有用备用功能 |
|---|---|---|
| 1、20 | `DVCC`、`DVSS` | 1.8–3.6 V 电源和地；在 IC 附近旁路。 |
| 2、5 | `P1.0`、`P1.3` | ADC A0/A3、比较器输入；P1.0 也是 ACLK/Timer0 时钟，P1.3 也是 ADC 时钟/参考。 |
| 3、4 | `P1.1`、`P1.2` | USCI_A0 UART RX/TX 或 SPI SOMI/SIMO；ADC A1/A2；Timer0_A。 |
| 6、7 | `P1.4`、`P1.5` | USCI_B0 SPI STE/时钟、USCI_A0 时钟/STE；ADC A4/A5。 |
| 8–13 | `P2.0`–`P2.5` | GPIO 和 Timer1_A 捕获/比较通道。 |
| 14、15 | `P1.6`、`P1.7` | USCI_B0 I²C SCL/SDA 或 SPI SOMI/SIMO；ADC A6/A7。 |
| 16、17 | `RST/NMI/SBWTDIO`、`TEST/SBWTCK` | 复位/NMI 和两线编程/调试。 |
| 18、19 | `XOUT/P2.7`、`XIN/P2.6` | 32.768 kHz 晶体引脚或 GPIO；P2.6 还具有 Timer0_A 功能。 |

## 连接与设置

- 在引脚 1 和 20 附近将 `DVCC` 去耦到 `DVSS`。保持电源和 GPIO 信号在数据手册 1.8–3.6 V 工作范围内。
- 对于 UART，将 `P1.1/UCA0RXD` 连接到另一设备的 TX，`P1.2/UCA0TXD` 连接到其 RX。对于 I²C，使用 `P1.6/UCB0SCL` 和 `P1.7/UCB0SDA`，并连接到所选 I/O 电源的合适上拉。
- 对于 32.768 kHz 晶体，将其跨接在 `XIN/P2.6`（引脚 19）和 `XOUT/P2.7`（引脚 18）之间，并使用晶体和时钟配置规定的负载网络。晶体振荡器不使用时，这些引脚可作为 GPIO。
- 暴露 `RST/SBWTDIO`（引脚 16）、`TEST/SBWTCK`（引脚 17）、电源和地，用于 Spy-Bi-Wire 编程。避免使用会扭曲调试数据信号的大复位滤波电容。

32 引脚 QFN 和 28 引脚 TSSOP 变体具有不同的物理引脚编号；请使用 TI 数据手册中的封装图，而不是此 20 引脚映射。

来源：[Texas Instruments MSP430G2x53/G2x13 数据手册](https://www.ti.com/lit/ds/symlink/msp430g2553.pdf)。
