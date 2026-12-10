## 概述

**ATmega644P** 是由 Microchip Technology（原 Atmel）制造的 8 位 AVR RISC 微控制器。它采用适合面包板使用的大型 **40 引脚 DIP（DIP-40）** 封装（也有 44 引脚 TQFP/QFN），相比 ATmega328P 实现了大幅升级：Flash 存储器翻倍（**$64\text{ KB}$**）、SRAM 翻倍（**$4\text{ KB}$**）、**32 个 GPIO 引脚**，以及**两个独立的硬件 USART**。

ATmega644P 可在 **$1.8\text{V}$ 至 $5.5\text{V}$ DC** 供电下以最高 **$20\text{ MHz}$** 运行，在创客社区中获得了传奇般的地位：它是 **Sanguino** 开源开发板、早期 RepRap 3D 打印机控制板（**Gen6、Melzi**）以及 **Uzebox** 复古游戏主机的核心。当项目需要双硬件串口（例如 GPS + 蓝牙，或 MIDI + 调试）、大型显示帧缓冲区，或 32 条无需复用器的专用数字 I/O 线，并且必须使用全 DIP 通孔原型时，它是最佳选择。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 AVR RISC 架构 |
| **封装** | 40 引脚 DIP（DIP-40 / PDIP-40）/ 44 引脚 TQFP |
| **最大时钟频率** | $20\text{ MHz}$（Arduino / Sanguino 上标准为 $16\text{ MHz}$） |
| **Flash 存储器** | $64\text{ KB}$（系统内自编程） |
| **SRAM** | $4\text{ KB}$ 内部 SRAM |
| **EEPROM** | $2\text{ KB}$ 真正的非易失性 EEPROM |
| **电源电压范围** | $1.8\text{ V}$ 至 $5.5\text{ V}$ DC（$16\text{ MHz}$ 下为 $4.5\text{ V} \dots 5.5\text{ V}$） |
| **GPIO 数量** | 32 条可编程 I/O 线（端口 A、B、C、D） |
| **模拟** | 8 通道 10 位 ADC，支持差分输入与 $10\times/200\times$ 可编程增益 |
| **串行通信** | **2x 硬件 USART**（USART0、USART1）、1x SPI、1x I2C（TWI） |
| **编程** | ISP（SPI）/ JTAG / 串口引导程序 |

## 引脚排列（DIP-40 封装）

```
                            ┌───┴───┐
      (PCINT8/XCK0/T0) PB0 1│ 1   40│ PA0 (ADC0/PCINT0)
       (PCINT9/CLKO/T1) PB1 2│       │39 PA1 (ADC1/PCINT1)
   (PCINT10/INT2/AIN0) PB2 3│       │38 PA2 (ADC2/PCINT2)
    (PCINT11/OC0A/AIN1) PB3 4│       │37 PA3 (ADC3/PCINT3)
         (PCINT12/OC0B) PB4 5│       │36 PA4 (ADC4/PCINT4)
          (PCINT13/MOSI) PB5 6│       │35 PA5 (ADC5/PCINT5)
          (PCINT14/MISO) PB6 7│ATmega│34 PA6 (ADC6/PCINT6)
           (PCINT15/SCK) PB7 8│ 644P │33 PA7 (ADC7/PCINT7)
          (Active-Low) RESET 9│DIP-40│32 AREF
                   VCC 10│       │31 GND (AGND)
                   GND 11│       │30 AVCC
                 XTAL2 12│       │29 PC7 (TOSC2/PCINT23)
                 XTAL1 13│       │28 PC6 (TOSC1/PCINT22)
          (PCINT24/RXD0) PD0 14│       │27 PC5 (TDI/PCINT21)
          (PCINT25/TXD0) PD1 15│       │26 PC4 (TDO/PCINT20)
    (PCINT26/INT0/RXD1) PD2 16│       │25 PC3 (TMS/PCINT19)
    (PCINT27/INT1/TXD1) PD3 17│       │24 PC2 (TCK/PCINT18)
         (PCINT28/OC1B) PD4 18│       │23 PC1 (SDA/PCINT17)
         (PCINT29/OC1A) PD5 19│       │22 PC0 (SCL/PCINT16)
         (PCINT30/OC2B) PD6 20│       │21 PD7 (OC2A/PCINT31)
                            └───────┘
```

## 最小电路连接（16MHz 标准配置）

```
                            +5.0V Regulated DC
                                   │
              ┌────────────────────┼───────────────────┐
              │                    │                   │
        [Pin 10: VCC]        [Pin 30: AVCC]      [ 10kΩ Pull-Up ]
              │                    │                   │
        [ 100nF Cap ]        [ 100nF Cap ]       [Pin 9: RESET]
              │                    │                   │
        [Pin 11: GND] ─────────────┼─────────────[ 100nF DTR Cap ] ◄── FTDI DTR
              │                    │
              ├──────────────[Pin 31: GND]
              │
             GND
              │
  16MHz Crystal Setup:
    XTAL1 (Pin 13) ───┬───[ 16MHz Crystal ]───┬─── XTAL2 (Pin 12)
                      │                       │
                [ 22pF Cap ]             [ 22pF Cap ]
                      │                       │
                     GND                     GND
```

## 对比：ATmega644P 与 ATmega328P

| 参数 | ATmega644P | ATmega328P |
|---|---|---|
| **封装** | **40 引脚 DIP** | 28 引脚 DIP |
| **Flash 存储器** | **$64\text{ KB}$** | $32\text{ KB}$ |
| **SRAM** | **$4\text{ KB}$（4096 B）** | $2\text{ KB}$（2048 B） |
| **EEPROM** | **$2\text{ KB}$（2048 B）** | $1\text{ KB}$（1024 B） |
| **GPIO 线** | **32 个 GPIO** | 23 个 GPIO |
| **硬件 USART** | **2x USART（`Serial`、`Serial1`）** | 1x USART（`Serial`） |

## 常见错误

- **使 AVCC 悬空：** 引脚 30（`AVCC`）为整个端口 A 的模拟多路复用器和 ADC 电路供电。即使不使用 ADC，`AVCC` 也必须通过 $100\text{ nF}$ 去耦电容连接到 `VCC`。
- **引脚编号与 328P 不同：** ATmega644P 的引脚映射与 328P 并不相同。编写面向 Arduino 的代码时，请安装 **MightyCore** 板级支持包并选择正确的标准引脚映射。

## 备注

- **Arduino 内核：** 通过开源 **MightyCore** 包在 Arduino IDE 和 PlatformIO 中获得支持。
