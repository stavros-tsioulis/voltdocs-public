## 概述

**PIC18F4550** 是由 Microchip Technology 制造的高性能增强型 Flash 8 位微控制器。它提供 40 引脚通孔 **DIP-40** 封装（以及 44 引脚 TQFP/QFN），是 Microchip 的旗舰级 USB 微控制器，为 8 位 PIC 系列带来了原生 **USB 2.0 全速（12 Mbps）**能力。

PIC18F4550 借助内部 96MHz PLL 以高达 **$48\text{ MHz}$（$12\text{ MIPS}$）**的时钟频率运行，集成了 **$32\text{ KB}$ Flash 存储器**、**$2048\text{ Bytes}$ RAM**（其中 1KB 双端口 RAM 专用于 USB 端点）、**$256\text{ Bytes}$ EEPROM**、**13 通道 10 位 $100\text{ ksps}$ ADC**、带全桥电机控制的增强型 CCP（ECCP）PWM 模块，以及主同步串行端口（MSSP，用于 SPI 与 I2C）。它曾著名地驱动了开源 **PICkit 2 编程器克隆版**、DIY USB 示波器、飞行模拟摇杆面板以及自定义 USB HID 外设。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 PIC18 RISC（75 条指令 + 8 条扩展指令） |
| **封装** | 40 引脚 DIP（DIP-40 / PDIP-40）/ 44 引脚 TQFP / 44 引脚 QFN |
| **最大时钟频率** | $48\text{ MHz}$（$12\text{ MIPS}$ 指令执行速度） |
| **USB 外设** | 通用串行总线 2.0 全速（12 Mbps）/ 低速（1.5 Mbps） |
| **Flash 程序存储器** | 32768 字节（$32\text{ KB}$，16384 字） |
| **数据 RAM** | 2048 字节（$2\text{ KB}$，其中包含 1KB 专用 USB 缓冲 RAM） |
| **数据 EEPROM** | 256 字节真正的非易失性 EEPROM |
| **工作电压（`VDD`）** | $4.2\text{ V}$ 至 $5.5\text{ V}$ DC（USB 工作）/ $2.0\text{V} \dots 5.5\text{V}$（PIC18LF4550） |
| **GPIO 数量** | 35 个 I/O 引脚（端口 A、B、C、D、E） |
| **ADC 通道** | 13 通道（10 位分辨率，100 ksps） |
| **PWM / 定时器** | 1x ECCP（全桥）+ 1x CCP + 4 个定时器（Timer0/1/2/3） |
| **串行总线** | 增强型 USART（LIN / 自动波特率）、MSSP（SPI / I2C） |

## 引脚排列（DIP-40 封装）

```
                            ┌───┴───┐
      (Active-Low) MCLR/VPP 1│ 1   40│ RB7 (KBI3/PGD)
          (AN0/C1IN-) RA0   2│       │39 RB6 (KBI2/PGC)
          (AN1/C2IN-) RA1   3│       │38 RB5 (KBI1/PGM)
        (AN2/VREF-/CVREF)RA2 4│       │37 RB4 (KBI0/AN11)
             (AN3/VREF+) RA3 5│PIC18F│36 RB3 (AN9/CCP2/VPO)
          (T0CKI/C1OUT) RA4 6│ 4550  │35 RB2 (AN8/INT2/VMO)
          (AN4/SS/HLVD) RA5 7│DIP-40 │34 RB1 (AN10/INT1/SCK/SCL)
             (AN5/CK1SP) RE0 8│       │33 RB0 (AN12/INT0/FLT0/SDI/SDA)
             (AN6/CK2SP) RE1 9│       │32 VDD (+5V Digital)
             (AN7/OESPR) RE2 10│      │31 VSS (GND)
                    VDD 11│       │30 RD7 (PSP7)
                    VSS 12│       │29 RD6 (PSP6)
      (OSC1/CLKI/RA7)  OSC1 13│      │28 RD5 (PSP5/P1B)
      (OSC2/CLKO/RA6)  OSC2 14│      │27 RD4 (PSP4/P1D)
              (T1OSO/T13CKI) RC0 15│ │26 RC7 (RX/DT/SDO)
             (T1OSI/CCP2) RC1 16│     │25 RC6 (TX/CK)
             (CCP1/P1A) RC2 17│       │24 RC5 (D+ / VP)
             (USB 3.3V) VUSB 18│      │23 RC4 (D- / VM)
             (SPP0/RD0) RD0 19│       │22 RD3 (PSP3)
             (SPP1/RD1) RD1 20│       │21 RD2 (PSP2)
                            └───────┘
```

## 最小电路与 USB 连接

```
         USB Type-B / Type-C Connector
         ┌─────────────────────────────┐
         │ VBUS (+5V) ─────────────────┼─────────┬──────────────► [Pin 11 & 32: VDD]
         │                             │         │                     PIC18F4550
         │                             │   [ 100nF Cap ]               DIP-40
         │                             │         │              [Pin 18: VUSB] ──[ 470nF Cap ]── GND
         │                             │         │
         │ D- ─────────────────────────┼─────────┼──────────────► [Pin 23: RC4 / D-]
         │ D+ ─────────────────────────┼─────────┼──────────────► [Pin 24: RC5 / D+]
         │                             │         │
         │ GND ────────────────────────┼─────────┴──────────────► [Pin 12 & 31: VSS]
         └─────────────────────────────┘

  20MHz Crystal + Internal 96MHz PLL Configuration:
    OSC1 (Pin 13) ───┬───[ 20MHz Crystal ]───┬─── OSC2 (Pin 14)
                     │                       │
               [ 22pF Cap ]             [ 22pF Cap ]
                     │                       │
                    GND                     GND
```

## 常见错误

- **缺少 VUSB 旁路电容：** 引脚 18（`VUSB`）是内部 3.3V USB 稳压器的输出。如果使用内部收发器，引脚 18 **必须通过 $220\text{ nF}$ 至 $470\text{ nF}$ 的低 ESR 陶瓷电容接地**。缺少此电容时，USB 引擎将无法初始化或会丢包。
- **USB 时钟的配置熔丝设置错误：** 要用 20MHz 晶体让 USB 引擎运行在 48MHz，配置位必须设置为 5 分频（`PLLDIV = 5`）、使能 96MHz PLL（`CPUDIV = OSC1_PLL2`），并选择 PLL 作为 USB 时钟源（`USBDIV = 2`）。

## 备注

- **编程：** 由 PICkit 2/3/4、MPLAB ICD 以及使用 MPLAB X IDE 和 XC8 编译器的自定义 USB 引导程序支持。
