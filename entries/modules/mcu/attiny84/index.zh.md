## 概述

**ATtiny84**（ATtiny84A）是由 Microchip Technology（原 Atmel）制造的 14 引脚 8 位 AVR RISC 微控制器。它提供紧凑的 **DIP-14** 通孔与 **SOIC-14** 表面贴装封装，填补了紧凑的 8 引脚 ATtiny85（5 条可用 I/O 线）与较大的 28 引脚 ATmega328P 之间的空白。

ATtiny84 可在 **$1.8\text{V}$ 至 $5.5\text{V}$ DC** 下以最高 **$20\text{ MHz}$** 运行，提供 **$8\text{ KB}$ Flash**、**$512\text{ Bytes}$ SRAM**、**$512\text{ Bytes}$ EEPROM**、带可编程 $20\times$ 差分增益的 **8 通道 10 位 ADC**、带输入捕获的 **16 位 Timer1**、四路硬件 PWM 输出，以及一个通用串行接口（**USI**，用于 SPI 与 I2C）。借助 Spence Konde 的 **ATTinyCore** 提供的完整 Arduino 内核支持，它成为矩阵键盘解码器、多传感器模拟数据节点，以及需要比 ATtiny85 更多引脚但又不愿采用 28 引脚 DIP 芯片物理尺寸的自定义紧凑 PCB 模块的热门选择。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 AVR RISC 架构 |
| **封装** | 14 引脚 DIP（DIP-14 / PDIP-14）/ 14 引脚 SOIC / 20 引脚 QFN |
| **最大时钟频率** | $20\text{ MHz}$（$8\text{ MHz}$ 校准内部 RC 振荡器） |
| **Flash 存储器** | $8192\text{ Bytes}$（$8\text{ KB}$）非易失性存储 |
| **SRAM** | $512\text{ Bytes}$ 内部 RAM |
| **EEPROM** | $512\text{ Bytes}$ 真正的非易失性 EEPROM |
| **电源电压范围** | $1.8\text{ V}$ 至 $5.5\text{ V}$ DC（$10\text{MHz}$ 下为 $2.7\text{V} \dots 5.5\text{V}$，$20\text{MHz}$ 下为 $4.5\text{V} \dots 5.5\text{V}$） |
| **GPIO 数量** | 12 条可编程 I/O 线（端口 A 和 B） |
| **模拟外设** | 8 通道 10 位 ADC + $20\times$ 差分增益 + 内部温度传感器 |
| **定时器** | 1x 8 位 Timer0 + 1x 16 位 Timer1，带 4 个 PWM 通道 |
| **串行总线** | USI（用于 SPI / I2C 的通用串行接口）、ISP（SPI） |

## 引脚排列（DIP-14 封装）

```
                            ┌───┴───┐
                   VCC 1│ 1   14│ GND (0V)
     (PCINT8/XTAL1) PB0 2│       │13 PA0 (ADC0/AREF/PCINT0)
     (PCINT9/XTAL2) PB1 3│ATtiny │12 PA1 (ADC1/AIN0/PCINT1)
   (Active-Low/dW) PB3 4│  84   │11 PA2 (ADC2/AIN1/PCINT2)
    (PCINT10/INT0) PB2 5│DIP-14 │10 PA3 (ADC3/T0/PCINT3)
(ADC7/OC0B/ICP1) PA7 6│       │9  PA4 (ADC4/USCK/SCL/SCK)
(ADC6/OC1A/DI)   PA6 7│       │8  PA5 (ADC5/DO/MISO/OC1B)
                            └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（$+1.8\text{ V}$ 至 $+5.5\text{ V}$ DC） |
| 2 | `PB0` | GPIO / 时钟 | `XTAL1`（晶体输入）/ `CLKI` / `PCINT8` |
| 3 | `PB1` | GPIO / 时钟 | `XTAL2`（晶体输出）/ `PCINT9` |
| 4 | `PB3` | GPIO / 复位 | 低电平有效复位 / `dW`（debugWIRE）/ `PCINT11` |
| 5 | `PB2` | GPIO / 数字 | 外部中断 `INT0` / `OC0A` / `PCINT10` |
| 6 | `PA7` | GPIO / 模拟 | `ADC7` / `OC0B`（PWM）/ Timer1 `ICP1` / `PCINT7` |
| 7 | `PA6` | GPIO / SPI | `MOSI`（ISP）/ `ADC6` / `OC1A` / USI 数据输入 `DI` / `SDA` |
| 8 | `PA5` | GPIO / SPI | `MISO`（ISP）/ `ADC5` / `OC1B`（PWM）/ USI 数据输出 `DO` |
| 9 | `PA4` | GPIO / SPI | `SCK`（ISP）/ `ADC4` / USI 时钟 `USCK` / `SCL` |
| 10, 11, 12 | `PA3`-`PA1` | GPIO / 模拟 | `ADC3`-`ADC1` / 模拟比较器 `AIN0`/`AIN1` |
| 13 | `PA0` | GPIO / 模拟 | `ADC0` / 模拟参考 `AREF` |
| 14 | `GND` | 电源 | 公共地参考（$0\text{ V}$） |

## 最小电路与 ISP 烧录连接

```
   Arduino as ISP / USBasp Programmer
   ┌────────────────────────────────┐
   │ 5V / 3.3V ─────────────────────┼─────────┬──────────────► [Pin 1: VCC]
   │                                │         │                     ATtiny84
   │                                │   [ 100nF Cap ]               DIP-14
   │                                │         │
   │ GND ───────────────────────────┼─────────┼──────────────► [Pin 14: GND]
   │ RESET (Pin 10 on Arduino) ─────┼─────────┼──────────────► [Pin 4: PB3 / RESET]
   │ MOSI (Pin 11 on Arduino) ──────┼─────────┼──────────────► [Pin 7: PA6 / MOSI]
   │ MISO (Pin 12 on Arduino) ──────┼─────────┼──────────────► [Pin 8: PA5 / MISO]
   │ SCK  (Pin 13 on Arduino) ──────┼─────────┼──────────────► [Pin 9: PA4 / SCK]
   └────────────────────────────────┘
```

## 对比：ATtiny84 与 ATtiny85 与 ATmega328P

| 参数 | ATtiny85 | ATtiny84 | ATmega328P |
|---|---|---|---|
| **封装** | 8 引脚 DIP | **14 引脚 DIP** | 28 引脚 DIP |
| **可用 GPIO** | 5 个 GPIO | **默认 11 个**（若通过熔丝禁用 RESET 则为 12 个） | 23 个 GPIO |
| **Flash 存储器** | $8\text{ KB}$ | **$8\text{ KB}$** | $32\text{ KB}$ |
| **ADC 通道** | 4 通道 | **8 通道** | 6 通道（DIP） |
| **16 位定时器**| 0（两个 8 位） | **1x 16 位 Timer1** | 1x 16 位 Timer1 |

## 常见错误

- **SPI 引脚映射混淆：** 在 ATtiny85 上，SPI 引脚位于 PB0/PB1/PB2。在 ATtiny84 上，SPI 引脚（`MOSI`、`MISO`、`SCK`）位于 **PA6、PA5、PA4**。将设计从 ATtiny85 移植到 ATtiny84 时，请仔细核对接线。
- **RESET 引脚悬空：** 在电气噪声较大的电机或继电器驱动环境中，请使用外部 **$10\text{ k}\Omega$ 电阻**将引脚 4（`RESET`）上拉至 `VCC`。
- **时钟与电源不匹配：** 20 MHz 速度等级需要至少 4.5 V 电压。在 1.8 V 下，规格允许的最高频率为 4 MHz。

## 备注

- **Arduino 内核：** 由 Spence Konde 的开源 **ATTinyCore** 板级支持包完全支持。
