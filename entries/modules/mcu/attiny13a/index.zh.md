## 概述

**ATtiny13A** 是由 Microchip Technology（原 Atmel）制造的超紧凑、超低成本的 8 位 AVR RISC 微控制器。它采用 8 引脚通孔 **DIP-8** 以及表面贴装 **SOIC-8** 封装，提供了现有最精简的裸机 AVR 处理平台。

ATtiny13A 可在 **$1.8\text{V}$ 至 $5.5\text{V}$ DC** 下运行，具备 **picoPower 技术**（休眠电流 $< 0.1\ \mu\text{A}$），集成了 **$1\text{ KB}$ Flash（$1024\text{ Bytes}$）**、**$64\text{ Bytes}$ SRAM**、**$64\text{ Bytes}$ EEPROM**、6 个可编程 GPIO、4 通道 10 位 ADC，以及来自内部 8 位定时器的 2 路硬件 PWM 输出。借助 **MicroCore** 提供的专用 Arduino 内核支持，它在 DIY 电子社区中广受赞誉，被用于驱动**战术 LED 手电筒固件（Biscotti / Guppydrv / ToyKeeper AMC7135 驱动）、简易舵机解码器、RGB LED 氛围蜡烛以及微型智能电池监测器**。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 AVR RISC 架构 |
| **封装** | 8 引脚 DIP（DIP-8）/ 8 引脚 SOIC / 10 引脚 QFN |
| **内部振荡器** | 经过校准的 RC 振荡器 $9.6\text{ MHz}$ / $4.8\text{ MHz}$ / $128\text{ kHz}$ |
| **Flash 存储器** | $1024\text{ Bytes}$（$1\text{ KB}$）非易失性存储 |
| **SRAM** | $64\text{ Bytes}$ 内部 RAM |
| **EEPROM** | $64\text{ Bytes}$ 非易失性数据 EEPROM |
| **电源电压范围** | $1.8\text{ V}$ 至 $5.5\text{ V}$ DC（$20\text{MHz}$ 下为 $4.5\text{V} \dots 5.5\text{V}$） |
| **深度休眠电流** | $1.8\text{V}$ 下 $< 0.1\ \mu\text{A}$（掉电模式） |
| **GPIO 数量** | 6 条可编程 I/O 线（PB0 至 PB5） |
| **模拟外设** | 4 通道 10 位 ADC（15 ksps）+ 模拟比较器 |
| **定时器 / PWM** | 1x 8 位定时器/计数器，带 2 个 PWM 通道（`OC0A`、`OC0B`） |
| **编程接口** | 在线编程（通过 SPI 的 ISP：MOSI、MISO、SCK、RESET） |

## 引脚排列（DIP-8 封装）

```
                            ┌───┴───┐
      (Active-Low/ADC0) PB5 1│ 1   8 │ VCC (+1.8V to +5.5V)
       (ADC3/CLKI/PCINT3) PB3 2│ATtiny│ 7 PB2 (SCK/ADC1/PCINT2)
       (ADC2/CLKO/PCINT4) PB4 3│ 13A  │ 6 PB1 (MISO/OC0B/PCINT1)
                          GND 4│DIP-8 │ 5 PB0 (MOSI/OC0A/PCINT0)
                            └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `PB5` | GPIO / 复位 | 低电平有效复位 / `ADC0` / `PCINT5` / `dW`（debugWIRE） |
| 2 | `PB3` | GPIO / 模拟 | `ADC3` / 外部时钟输入（`CLKI`）/ `PCINT3` |
| 3 | `PB4` | GPIO / 模拟 | `ADC2` / 时钟输出（`CLKO`）/ `PCINT4` |
| 4 | `GND` | 电源 | 公共地参考（$0\text{ V}$） |
| 5 | `PB0` | GPIO / 数字 | `MOSI`（ISP）/ `OC0A`（PWM 输出 0）/ `AIN0` / `PCINT0` |
| 6 | `PB1` | GPIO / 数字 | `MISO`（ISP）/ `OC0B`（PWM 输出 1）/ `AIN1` / `PCINT1` |
| 7 | `PB2` | GPIO / 数字 | `SCK`（ISP）/ `ADC1` / `T0`（定时器时钟）/ `PCINT2` |
| 8 | `VCC` | 电源 | 电源电压（$+1.8\text{ V}$ 至 $+5.5\text{ V}$ DC） |

## 最小电路与 ISP 烧录连接

```
   Arduino as ISP / USBasp Programmer
   ┌────────────────────────────────┐
   │ 5V / 3.3V ─────────────────────┼─────────┬──────────────► [Pin 8: VCC]
   │                                │         │                     ATtiny13A
   │                                │   [ 100nF Cap ]               DIP-8
   │                                │         │
   │ GND ───────────────────────────┼─────────┼──────────────► [Pin 4: GND]
   │ RESET (Pin 10 on Arduino) ─────┼─────────┼──────────────► [Pin 1: PB5 / RESET]
   │ MOSI (Pin 11 on Arduino) ──────┼─────────┼──────────────► [Pin 5: PB0 / MOSI]
   │ MISO (Pin 12 on Arduino) ──────┼─────────┼──────────────► [Pin 6: PB1 / MISO]
   │ SCK  (Pin 13 on Arduino) ──────┼─────────┼──────────────► [Pin 7: PB2 / SCK]
   └────────────────────────────────┘
```

## 对比：ATtiny13A 与 ATtiny85

| 参数 | ATtiny13A | ATtiny85 |
|---|---|---|
| **引脚排列** | **完全相同的 8 引脚 DIP / SOIC** | 相同的 8 引脚 DIP / SOIC |
| **Flash 存储器** | $1024\text{ Bytes}$（$1\text{ KB}$） | $8192\text{ Bytes}$（$8\text{ KB}$） |
| **SRAM** | $64\text{ Bytes}$ | $512\text{ Bytes}$ |
| **EEPROM** | $64\text{ Bytes}$ | $512\text{ Bytes}$ |
| **定时器** | 1x 8 位定时器（2 路 PWM） | 2x 定时器（1x 8 位，1x 高速 64MHz 8 位） |
| **价格** | $\approx \$0.30 - \$0.50$ | $\approx \$1.10 - \$1.50$ |

## 常见错误

- **使用标准 C 库导致 RAM 耗尽：** 只有 $64\text{ Bytes}$ 的 RAM，应避免使用 `sprintf`、繁重的字符串操作或大型全局数组。尽量减少局部变量。
- **使用官方 Arduino 内核而非 MicroCore 进行烧录：** 标准 Arduino 内核的额外开销会立刻超出 $1024\text{ Byte}$ 的 Flash 限制。安装 MCUdude 的 **MicroCore**，它去除了运行时冗余，可在几百字节内完整使用 `digitalWrite()`、`analogRead()` 和 `delay()`。
- **禁用 RESET 引脚（`RSTDISBL` 熔丝）：** 为把引脚 1 用作 PB5 而禁用复位后，将无法再进行 SPI 编程。此时需要高压串行编程（HVSP，在 Reset 上加 12V）才能擦除并恢复芯片。

## 备注

- **Arduino 内核：** 通过开源 **MicroCore** 板级支持包获得支持。
