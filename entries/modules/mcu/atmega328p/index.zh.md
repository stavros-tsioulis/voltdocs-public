## 概述

**ATmega328P** 是开源硬件历史上最具标志性的 8 位 AVR RISC 微控制器 IC。它最初由 Atmel（现为 Microchip Technology）设计，是驱动 **Arduino Uno R3**、**Arduino Nano** 和 **Arduino Pro Mini** 开发板的核心微控制器芯片。

ATmega328P 具备 **$32\text{ KB}$ 的 ISP Flash 存储器**、**$2\text{ KB}$ 的 SRAM** 和 **$1\text{ KB}$ 的 EEPROM**，可在 **$1.8\text{V}$ 至 $5.5\text{V}$ DC** 的宽电源电压范围内以最高 **$20\text{ MHz}$** 的时钟速度运行。它采用适合初学者的 28 引脚 DIP 封装（DIP-28），可在面包板上搭建独立的微控制器电路原型。

## 快速参考

| | |
|---|---|
| **CPU 架构** | 8 位 AVR RISC（131 条强大指令，32x8 工作寄存器） |
| **最大时钟频率** | 在 $4.5\text{V} \dots 5.5\text{V}$ 下为 $20\text{ MHz}$（Arduino 标准时钟为 $16\text{ MHz}$） |
| **存储器划分** | $32\text{ KB}$ Flash、$2\text{ KB}$ SRAM、$1\text{ KB}$ EEPROM |
| **工作电压（`VCC`）**| 1.8 V 至 5.5 V DC（标称 5.0 V） |
| **封装** | 28 引脚 DIP（ATmega328P-PU）/ 32 引脚 TQFP（ATmega328P-AU） |
| **I/O 与 PWM** | 23 条可编程 GPIO 线、6 个 PWM 通道（8 位） |
| **模拟外设** | 6 通道 10 位 ADC（TQFP 封装为 8 通道） |
| **通信总线** | 1x USART（硬件串口）、1x SPI、1x $I^2C$（TWI） |
| **编程接口** | 通过 SPI 的在线编程（ISP / ICSP）以及 UART 引导程序 |

## 引脚排列（28 引脚 DIP 封装 - ATmega328P-PU）

```pinout
ic
```


```
                       ┌───┴───┐
     (PC6/RESET) RESET ─┤ 1  28 ├─ PC5 (ADC5/SCL)
        (PD0/RXD) RXD ─┤ 2  27 ├─ PC4 (ADC4/SDA)
        (PD1/TXD) TXD ─┤ 3  26 ├─ PC3 (ADC3)
       (PD2/INT0) D2  ─┤ 4  25 ├─ PC2 (ADC2)
  (PD3/INT1/PWM) D3  ─┤ 5  24 ├─ PC1 (ADC1)
             (PD4) D4  ─┤ 6  23 ├─ PC0 (ADC0)
                   VCC ─┤ 7  22 ├─ GND
                   GND ─┤ 8  21 ├─ AREF
     (PB6/XTAL1) XTAL1 ─┤ 9  20 ├─ AVCC
     (PB7/XTAL2) XTAL2 ─┤ 10 19 ├─ PB5 (SCK/D13/LED)
       (PD5/PWM) D5  ─┤ 11 18 ├─ PB4 (MISO/D12)
       (PD6/PWM) D6  ─┤ 12 17 ├─ PB3 (MOSI/PWM/D11)
             (PD7) D7  ─┤ 13 16 ├─ PB2 (SS/PWM/D10)
             (PB0) D8  ─┤ 14 15 ├─ PB1 (PWM/D9)
                       └───────┘
```

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 1.8 | 5.0 | 5.5 | V | DC 供电 |
| 活动电源电流 | $I_{CC}$ | — | 1.5 | 9.0 | mA | $V_{CC} = 5.0\text{V}, f_{CLK} = 16\text{MHz}$ |
| 掉电休眠电流| $I_{pd}$ | — | 0.1 | 1.0 | µA | $V_{CC} = 3.0\text{V}, T_A = 25^\circ\text{C}$ |
| GPIO 输出灌/拉电流 | $I_{IO}$ | -40 | — | +40 | mA | 每引脚绝对最大值（建议 20mA） |
| 系统时钟频率 | $f_{CLK}$ | 0 | 16.0 | 20.0 | MHz | $V_{CC} = 4.5\text{V} \dots 5.5\text{V}$ |
| Flash 耐久性 | $N_{END}$ | 10,000 | — | — | 次 | 写入/擦除次数 |

## 独立面包板电路（16MHz 晶振配置）

```
        +5V DC Power Supply
           │
        [Pin 7: VCC] ──┬── [ 0.1µF Capacitor ] ── GND
                       │
        [Pin 1: RESET] ─── [ 10kΩ Resistor ] ─── +5V
                       │
   (Crystal 16MHz)     ├─── [Pin 9: XTAL1]  ─── [ 22pF Cap ] ─── GND
                       └─── [Pin 10: XTAL2] ─── [ 22pF Cap ] ─── GND
```

## 接线（USBasp / Arduino ISP 烧录连接）

| ICSP 编程器 | → | ATmega328P DIP 引脚 | Arduino 引脚映射 |
|---|---|---|---|
| `VCC` | | 引脚 7（`VCC`） | 5V 电源 |
| `GND` | | 引脚 8（`GND`） | GND |
| `RESET` | | 引脚 1（`RESET`） | 复位引脚 |
| `MOSI` | | 引脚 17（`PB3`） | 数字 D11 |
| `MISO` | | 引脚 18（`PB4`） | 数字 D12 |
| `SCK` | | 引脚 19（`PB5`） | 数字 D13 |

## 示例（直接操作端口位翻转的裸机 C 代码）

```c
#include <avr/io.h>
#include <util/delay.h>

int main(void) {
    // 将 PB5（Arduino 引脚 13 的 LED）设为输出
    DDRB |= (1 << DDB5);

    while (1) {
        // 翻转 PB5 的高低电平
        PORTB ^= (1 << PORTB5);
        _delay_ms(500);
    }
    return 0;
}
```

## 常见错误

- **超出 40 mA 的 GPIO 电流限制：** 从单个 I/O 引脚汲取 $>40\text{ mA}$，或所有引脚合计 $>200\text{ mA}$，会烧毁输出驱动器。
- **忘记在晶振引脚上加 22pF 去耦电容：** 使用 $16\text{ MHz}$ 晶振运行独立 ATmega328P 时，若没有两个 $22\text{ pF}$ 陶瓷负载电容，时钟将无法起振。

## 备注

- **ATmega328P 与 ATtiny85 与 ATmega2560：** ATmega328P 在 28 引脚 DIP 中提供 $32\text{ KB}$ Flash；ATtiny85 在 8 引脚 DIP 中提供 $8\text{ KB}$；ATmega2560 在 100 引脚 TQFP 中提供 $256\text{ KB}$ Flash。
