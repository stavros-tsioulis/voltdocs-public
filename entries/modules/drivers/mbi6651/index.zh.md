## 概述

**MBI6651** 是 Macroblock 的恒流降压 LED 驱动器，集成开关。Macroblock 规定推荐电源范围为 **6–36 V**，输出电流**最高 1 A**。`SEN` 处的电阻设定 LED 电流，`DIM` 输入接受 PWM 调光。控制方案为滞环 PFM，因此开关频率随电路和工作点变化。

该器件提供 SOT-23-6 封装的 **MBI6651GST**、MSOP-8 封装的 **MBI6651GMS** 和 TO-252-5 封装的 **MBI6651GSD**。它们的物理引脚编号不同。[Macroblock 数据手册](https://www.neumueller.com/datenblatt/macroblock/MBI6651%20Datasheet%20VB.00-EN.pdf)给出了三种封装图纸和参考电路；[当前产品页面](https://www.mblock.com.tw/en/Driver_ICs/LED_Driver_ICs/detail/57)确认了 6–36 V 范围和 1 A 额定值。

## 封装引脚（俯视图）

| 信号 | SOT-23-6 GST | MSOP-8 GMS | TO-252-5 GSD | 功能 |
|---|---:|---:|---:|---|
| `SW` | 1 | 4 | 1 | 内部功率开关输出。 |
| `GND` | 2 | 5, 6 | 3 | 控制和开关电流回流。 |
| `DIM` | 3 | 3 | 2 | PWM 调光输入；低电平禁用电流。 |
| `SEN` | 4 | 2 | 4 | LED 电流检测输入。 |
| `VIN` | 6 | 1 | 5 | 6–36 V 输入电源。 |
| `NC` | 5 | 7, 8 | — | 无内部连接。 |
| 散热焊盘 | — | 接地 | 接地 | 连接到接地铜箔以散热。 |

## 设定 LED 电流

标称检测阈值为 0.1 V，因此 `ILED ≈ 0.1 V / RSEN`。例如，0.1 Ω 检测电阻可设定约 1 A。根据预期电流选择其容差和功率额定值。按 Macroblock 所示放置电阻和检测走线，远离开关环路。

Macroblock 的参考电路使用电感、续流二极管、检测电阻以及输入/输出电容。数据手册中的 96% 效率是在 12 V 输入、350 mA 和三个 LED 下测得的；效率随电路变化。对于 PWM 调光，数据手册描述了 100 Hz–1 kHz 工作。`DIM` 具有内部上拉，因此悬空时可全电流工作；拉低则关闭 LED。
