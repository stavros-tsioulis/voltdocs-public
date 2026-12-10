## 概述

**ATtiny2313**（ATtiny2313A）是由 Microchip Technology（原 Atmel）制造的 20 引脚 8 位 AVR 微控制器，提供 **PDIP-20** 与 **SOIC-20** 封装。它具有完整的硬件 USART 和 18 条可编程 I/O 线，不过 PA2 默认用于复位。

ATtiny2313 可在 **$1.8\text{V}$ 至 $5.5\text{V}$ DC** 下以最高 **$20\text{ MHz}$** 运行，具备 **$2\text{ KB}$ Flash**、**$128\text{ Bytes}$ SRAM**、**$128\text{ Bytes}$ EEPROM**、一个 8 位定时器、一个带 **4 路 PWM 输出**的 16 位定时器、一个模拟比较器，以及一个通用串行接口（**USI**，支持 SPI 与 I2C）。由于内置硬件 UART 收发器，它在 2000 年代的 DIY 电子杂志（*Nuts & Volts、Elektor、Circuit Cellar*）中被广泛介绍，用于专用串行显示控制器、LED 点阵驱动器、频率计和 MIDI 处理器。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 AVR RISC 架构 |
| **封装** | 20 引脚 DIP（DIP-20 / PDIP-20）/ 20 引脚 SOIC / 20 引脚 QFN |
| **最大时钟频率** | $20\text{ MHz}$（$8\text{ MHz}$ 校准内部 RC 振荡器） |
| **Flash 存储器** | $2048\text{ Bytes}$（$2\text{ KB}$）非易失性存储 |
| **SRAM** | $128\text{ Bytes}$ 内部 RAM |
| **EEPROM** | $128\text{ Bytes}$ 非易失性数据存储 |
| **电源电压范围** | $1.8\text{ V}$ 至 $5.5\text{ V}$ DC（$10\text{MHz}$ 下为 $2.7\text{V} \dots 5.5\text{V}$，$20\text{MHz}$ 下为 $4.5\text{V} \dots 5.5\text{V}$） |
| **GPIO 数量** | 使能复位时可用 17 个；若禁用复位熔丝则为 18 个 |
| **硬件 USART** | 全双工硬件 UART（引脚 `PD0/RXD`、`PD1/TXD`） |
| **PWM 通道** | 4 个 PWM 通道（`OC0A`、`OC0B`、`OC1A`、`OC1B`） |
| **串行总线** | USI（用于 SPI / I2C 的通用串行接口） |

## 引脚排列（DIP-20 封装）

```
                            ┌───┴───┐
      (Active-Low/dW) PA2 1│ 1   20│ VCC (+1.8V to +5.5V)
             (RXD) PD0 2│       │19 PB7 (USCK / SCL / SCK)
             (TXD) PD1 3│       │18 PB6 (DO / MISO)
           (XTAL2) PA1 4│ATtiny │17 PB5 (DI / SDA / MOSI)
           (XTAL1) PA0 5│ 2313  │16 PB4 (OC1B / PCINT4)
          (CKOUT) PD2 6│DIP-20 │15 PB3 (OC1A / PCINT3)
            (INT1) PD3 7│       │14 PB2 (OC0A / PCINT2)
              (T0) PD4 8│       │13 PB1 (AIN1 / PCINT1)
         (OC0B/T1) PD5 9│       │12 PB0 (AIN0 / PCINT0)
                   GND 10│      │11 PD6 (ICP)
                            └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `PA2 / RESET` | GPIO / 复位 | 低电平有效复位 / `dW`（debugWIRE）/ `PCINT10`；要用作 GPIO 需通过熔丝禁用复位 |
| 2 | `PD0 / RXD` | GPIO / 数字 | 硬件 UART 接收 `RXD` / `PCINT11` |
| 3 | `PD1 / TXD` | GPIO / 数字 | 硬件 UART 发送 `TXD` / `PCINT12` |
| 4, 5 | `PA1`, `PA0` | GPIO / 时钟 | 晶体振荡器引脚（`XTAL2`、`XTAL1`） |
| 6 | `PD2` | GPIO / 数字 | `INT0` / `CKOUT` / `XCK` |
| 7, 8, 9 | `PD3`-`PD5` | GPIO / 数字 | `INT1` / Timer0 `T0` / Timer1 `T1` / PWM `OC0B` |
| 10 | `GND` | 电源 | 公共地参考（$0\text{ V}$） |
| 11 | `PD6` | GPIO / 数字 | Timer1 输入捕获引脚（`ICP`） |
| 12, 13 | `PB0`, `PB1` | GPIO / 模拟 | 模拟比较器输入（`AIN0`、`AIN1`） |
| 14, 15, 16| `PB2`-`PB4` | GPIO / 数字 | PWM 通道 `OC0A`、`OC1A`、`OC1B` |
| 17 | `PB5 / MOSI` | GPIO / SPI | `MOSI`（ISP）/ USI 数据输入 `DI` / I2C `SDA` |
| 18 | `PB6 / MISO` | GPIO / SPI | `MISO`（ISP）/ USI 数据输出 `DO` |
| 19 | `PB7 / SCK` | GPIO / SPI | `SCK`（ISP）/ USI 时钟 `USCK` / I2C `SCL` |
| 20 | `VCC` | 电源 | 电源电压（$+1.8\text{ V}$ 至 $+5.5\text{ V}$ DC） |

## 最小串行通信连接

```
   FTDI USB-to-UART Adapter
   ┌────────────────────────────────┐
   │ 5V / 3.3V ─────────────────────┼─────────┬──────────────► [Pin 20: VCC]
   │                                │         │                     ATtiny2313
   │                                │   [ 100nF Cap ]               DIP-20
   │                                │         │
   │ GND ───────────────────────────┼─────────┼──────────────► [Pin 10: GND]
   │ TXD ───────────────────────────┼─────────┼──────────────► [Pin 2: PD0 / RXD]
   │ RXD ───────────────────────────┼─────────┴──────────────► [Pin 3: PD1 / TXD]
   └────────────────────────────────┘
```

## 常见错误

- **没有内置 ADC：** 与 ATtiny85 或 ATmega328P 不同，ATtiny2313 **没有模数转换器（ADC）**。它只有一个模拟比较器（位于 `PB0/PB1` 引脚）。如果需要读取多通道 ADC，请选择 ATtiny84 或 ATmega328P。
- **串口缓冲导致 RAM 不足：** ATtiny2313 只有 $128\text{ Bytes}$ 的 RAM。标准 Arduino `HardwareSerial` 的环形缓冲区每个占 $64\text{ Bytes}$（RX+TX 共 $128\text{ Bytes}$），会占用 100% 的 RAM。使用 **ATTinyCore** Arduino 板级支持包时，请在工具菜单中配置最小串口缓冲选项（$16\text{ Bytes}$ 或 $8\text{ Bytes}$）。

## 备注

- **引脚兼容的即插即用升级：** **ATtiny4313** 将 Flash 提升至 $4\text{ KB}$，RAM 提升至 $256\text{ Bytes}$。
- **Arduino 内核：** 由 Spence Konde 的开源 **ATTinyCore** 板级支持包完全支持。
