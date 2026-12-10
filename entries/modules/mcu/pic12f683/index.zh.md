## 概述

**PIC12F683** 是 Microchip Technology 制造的紧凑 8 引脚基于 Flash 的 8 位 CMOS 微控制器。它提供 8 引脚通孔 **DIP-8** 和表面贴装 **SOIC-8** 封装，具有 Microchip 的 **nanoWatt 技术**（待机功耗 $< 1\ \mu\text{A}$）和内部软件可选 $8\text{ MHz}$ 精密 RC 振荡器。

PIC12F683 配备 **2K 字（$3.5\text{ KB}$）Flash 程序存储器**、**128 字节 RAM**、**256 字节 EEPROM**、4 通道 10 位 ADC、三个硬件定时器、一个模拟比较器和一个捕获/比较/PWM（CCP）模块，在 DIY 电子中因**游戏机改装（连发 modchip）、舵机测试器、智能 RGB 照明控制器和超紧凑电池监视器**而广为人知。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 PIC 中端 RISC（35 条指令） |
| **封装** | 8 引脚 DIP（DIP-8 / PDIP-8）/ 8 引脚 SOIC / 8 引脚 DFN |
| **最大时钟频率** | $20\text{ MHz}$（软件校准内部 RC $8\text{ MHz}$） |
| **Flash 程序存储器** | 2048 字（$3.5\text{ KB}$，14 位字宽） |
| **数据 RAM** | 128 字节 |
| **数据 EEPROM** | 256 字节真正非易失 EEPROM |
| **工作电压（`VDD`）** | $2.0\text{ V}$ 至 $5.5\text{ V}$ DC（$20\text{MHz}$ 时为 $4.5\text{V} \dots 5.5\text{V}$） |
| **GPIO 数量** | 6 个 I/O 引脚（GP0 至 GP5；GP3 仅输入） |
| **ADC 通道** | 4 通道（10 位分辨率） |
| **CCP / PWM** | 1 个捕获/比较/PWM 模块（10 位 PWM 分辨率） |
| **在线串行编程** | 通过 `GP0`（ICSPDAT）、`GP1`（ICSPCLK）和 `GP3`（MCLR/VPP）进行 ICSP |

## 引脚图（DIP-8 封装）

```
                            ┌───┴───┐
                  VDD (+5V) 1│ 1   8 │ VSS (GND 0V)
 (T1CKI/OSC1/CLKIN)     GP5 2│PIC12F │ 7 GP0 (AN0/CIN+/ICSPDAT)
 (AN3/T1G/OSC2/CLKOUT)  GP4 3│  683  │ 6 GP1 (AN1/CIN-/VREF/ICSPCLK)
 (低电平有效/VPP/MCLR)  GP3 4│ DIP-8 │ 5 GP2 (AN2/T0CKI/INT/COUT/CCP1)
                            └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VDD` | 电源 | 正电源电压（$+2.0\text{ V}$ 至 $+5.5\text{ V}$ DC） |
| 2 | `GP5` | GPIO / 时钟 | `T1CKI`（Timer1 时钟）/ `OSC1` / `CLKIN` |
| 3 | `GP4` | GPIO / 模拟 | `AN3` / `T1G`（Timer1 门控）/ `OSC2` / `CLKOUT` |
| 4 | `GP3` | 数字输入 | `MCLR`（主清零/复位）/ `VPP`（编程电压）（仅输入） |
| 5 | `GP2` | GPIO / 模拟 | `AN2` / `T0CKI` / `INT` / `COUT` / `CCP1`（PWM 输出） |
| 6 | `GP1` | GPIO / 模拟 | `AN1` / `CIN-` / `VREF` / `ICSPCLK`（编程时钟） |
| 7 | `GP0` | GPIO / 模拟 | `AN0` / `CIN+` / `ICSPDAT`（编程数据） |
| 8 | `VSS` | 电源 | 公共接地参考（$0\text{ V}$） |

## 编程连接（PICkit 3 / 4 / Snap ICSP 排针）

```
   PICkit ICSP 引脚                PIC12F683 DIP-8 引脚
   ┌──────────────┐                ┌──────────────────────┐
   │ 1: VPP / MCLR├───────────────►│ 引脚 4：GP3 / MCLR/VPP│
   │ 2: VDD (+5V) ├───────────────►│ 引脚 1：VDD (+5V)     │
   │ 3: VSS (GND) ├───────────────►│ 引脚 8：VSS (GND)     │
   │ 4: PGD (Data)├───────────────►│ 引脚 7：GP0 / ICSPDAT │
   │ 5: PGC (Clock)───────────────►│ 引脚 6：GP1 / ICSPCLK │
   └──────────────┘                └──────────────────────┘
```

## 常见错误

- **试图将 GP3 配置为输出：** 由于高压 `VPP`/`MCLR` 电路，引脚 4（`GP3`）在硬件上**仅输入**。它不能作为输出引脚驱动。
- **忘记为数字 I/O 设置 `ANSEL`：** 引脚 GP0、GP1、GP2 和 GP4 在上电时默认为模拟输入模式。在软件中写入 `ANSEL = 0;` 和 `CMCON0 = 7;` 以将引脚用作标准数字 GPIO。
- **MCLR 引脚悬空：** 如果 `MCLRE` 配置位为 ON，引脚 4 必须通过 **$10\text{ k}\Omega$ 上拉电阻**连接到 $V_{DD}$。或者，在配置字中配置内部 MCLR（`_MCLRE_OFF`）。

## 注释

- **软件生态：** 使用 MPLAB X IDE 和免费 Microchip XC8 C 编译器，或开源 SDCC（`sdcc -mpic14`）编程。
