## 概述

**PIC16F628A** 是 Microchip Technology 制造的 18 引脚闪存 8 位 CMOS 微控制器。它提供 **PDIP-18** 和 **SOIC-18** 封装，是 PIC16F84A 设计的常见迁移目标。迁移固件时需要检查振荡器和外设配置。

PIC16F628A 可在 **$2.0\text{V}$ 至 $5.5\text{V}$ DC** 下、最高 **$20\text{ MHz}$** 运行（或使用内部 $4\text{ MHz}$ 校准 RC 振荡器，无需外部晶振），相比旧款 16F84A 大幅提升：**两倍闪存（$2\text{K words} / 3.5\text{ KB}$）**、**三倍以上 RAM（$224\text{ Bytes}$）**、**两倍 EEPROM（$128\text{ Bytes}$）**、完整的**可寻址硬件 USART（`RX`/`TX`）**、带可编程内部电压基准（$V_{REF}$）的双模拟比较器以及捕获/比较/PWM（CCP）模块。它是爱好者数字时钟、频率计和串行显示模块的主力器件。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 PIC 中端 RISC（35 条指令） |
| **封装** | 18 引脚 DIP（DIP-18 / PDIP-18）/ 18 引脚 SOIC / 20 引脚 SSOP |
| **最大时钟频率** | $20\text{ MHz}$（出厂内部 RC $4\text{ MHz}$） |
| **闪存程序存储器** | 2048 字（$3.5\text{ KB}$，14 位字） |
| **数据 RAM** | 224 字节 |
| **数据 EEPROM** | 128 字节 |
| **工作电压（`VDD`）** | $2.0\text{ V}$ 至 $5.5\text{ V}$ DC（$20\text{MHz}$ 时 $3.0\text{V} \dots 5.5\text{V}$） |
| **GPIO 数量** | 16 个 I/O 引脚（端口 A 和 B） |
| **硬件 USART** | 全双工可寻址 USART（`RB1/RX`、`RB2/TX`） |
| **模拟外设** | 2 个模拟比较器 + 可编程内部 $V_{REF}$ 模块 |
| **定时器 / PWM** | 3 个定时器（Timer0/1/2）+ 1 个 CCP 模块（10 位 PWM） |

## 引脚图（DIP-18 封装）

```
                            ┌───┴───┐
      (AN2/VREF)      RA2  1│ 1   18│ RA1 (AN1)
      (AN3/CMP1)      RA3  2│       │17 RA0 (AN0)
      (T0CKI/CMP2)    RA4  3│       │16 RA7 (OSC1/CLKIN)
      (MCLR/VPP)      RA5  4│PIC16F │15 RA6 (OSC2/CLKOUT)
                      VSS  5│ 628A  │14 VDD
              (INT)   RB0  6│DIP-18 │13 RB7 (T1OSI/PGD)
             (RX/DT)  RB1  7│       │12 RB6 (T1OSO/T1CKI/PGC)
             (TX/CK)  RB2  8│       │11 RB5
             (CCP1)   RB3  9│       │10 RB4 (PGM)
                            └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1, 2 | `RA2`, `RA3` | GPIO / 模拟 | `AN2` / `VREF` / `AN3` / 比较器 1 输入 |
| 3 | `RA4` | GPIO / 数字 | Timer0 时钟输入 `T0CKI` / 开漏输出 |
| 4 | `RA5 / MCLR`| 数字输入 | 低电平有效复位 / `VPP` / 通用输入 |
| 5 | `VSS` | 电源 | 公共地参考（$0\text{ V}$） |
| 6 | `RB0` | GPIO / 数字 | 外部中断 `INT` |
| 7 | `RB1` | GPIO / 数字 | 硬件 UART 接收 `RX` / 数据 `DT` |
| 8 | `RB2` | GPIO / 数字 | 硬件 UART 发送 `TX` / 时钟 `CK` |
| 9 | `RB3` | GPIO / 数字 | 捕获/比较/PWM 输出 `CCP1` |
| 10, 11 | `RB4`, `RB5` | GPIO / 数字 | 具电平变化中断的端口 B GPIO；`RB4` 还支持低压编程 `PGM` |
| 12 | `RB6` | GPIO / 数字 | 在线串行编程时钟 `PGC` / `T1CKI` |
| 13 | `RB7` | GPIO / 数字 | 在线串行编程数据 `PGD` / `T1OSI` |
| 14 | `VDD` | 电源 | 正电源电压（$+2.0\text{ V}$ 至 $+5.5\text{ V}$） |
| 15, 16 | `RA6`, `RA7` | GPIO / 时钟 | `OSC2`/`CLKOUT` 与 `OSC1`/`CLKIN`（使用内部 RC 时可作 GPIO） |
| 17, 18 | `RA0`, `RA1` | GPIO / 模拟 | `AN0`、`AN1` / 比较器输入 |

## 比较：PIC16F628A 与 PIC16F84A

| 参数 | PIC16F628A | PIC16F84A |
|---|---|---|
| **封装** | 提供 PDIP-18 | 提供 PDIP-18 |
| **内部振荡器** | **有（$4\text{ MHz}$ 校准 RC）** | 无（需晶振或 RC 网络） |
| **闪存** | **$2048\text{ Words}$（$3.5\text{ KB}$）** | $1024\text{ Words}$（$1.75\text{ KB}$） |
| **数据 RAM** | **$224\text{ Bytes}$** | $68\text{ Bytes}$ |
| **硬件 USART** | **有（引脚 RB1/RB2）** | 无（仅软件位操作） |
| **定时器 / PWM** | **3 个定时器 + CCP（PWM）** | 1 个定时器（仅 Timer0，无 PWM） |

## 常见错误

- **PORTA 模拟比较器默认状态：** 上电时 PORTA 引脚默认为模拟比较器输入。若要将 PORTA 用作通用数字 I/O，请在程序开头写入 `CMCON = 0x07;` 关闭比较器。
- **引脚 RA4 开漏行为：** 引脚 3（`RA4`）是**开漏输出**。驱动为高电平时它浮空；需要外部上拉电阻才能输出逻辑高电平。

## 注释

- **编程：** 兼容 PICkit 2、3、4、SNAP 以及使用 MPLAB X IDE 和 XC8 编译器的标准 ICSP 编程器。
