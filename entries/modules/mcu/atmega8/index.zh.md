## 概述

**ATmega8**（ATmega8A / ATmega8L）是 Microchip Technology（原 Atmel）制造的历史性 8 位 AVR RISC 微控制器，采用标准 **28 引脚 DIP（DIP-28）**封装。作为 ATmega168 和 ATmega328P 的直接前身，它驱动了第一代官方 **Arduino 板**（Arduino Serial、Arduino USB 和 Arduino NG），并且仍是无处不在的 **USBasp AVR 在线编程器**中的标准微控制器。

ATmega8 在 **$2.7\text{V}$ 至 $5.5\text{V}$ DC**（ATmega8A）下工作，时钟速度最高 **$16\text{ MHz}$**，具有 **$8\text{ KB}$ Flash**、**$1\text{ KB}$ SRAM**、**$512\text{ Bytes}$ EEPROM**、6 通道 10 位 ADC、三个 PWM 通道和硬件串行接口（USART、SPI、I2C）。由于它与 **ATmega328P 共享完全相同的 28 引脚 DIP 插座封装**，广泛用于预算型 AVR 构建、旧板维修和低成本自动测试器。

## 快速参考

| | |
|---|---|
| **CPU 内核** | 8 位 AVR RISC 架构 |
| **封装** | 28 引脚 DIP（DIP-28）/ 32 引脚 TQFP / 32 引脚 QFN |
| **最大时钟频率** | $16\text{ MHz}$（较旧 ATmega8L 为 $8\text{ MHz}$） |
| **Flash 存储器** | $8\text{ KB}$（系统内自编程） |
| **SRAM** | $1024\text{ Bytes}$（$1\text{ KB}$） |
| **EEPROM** | $512\text{ Bytes}$ |
| **电源电压范围** | $2.7\text{ V}$ 至 $5.5\text{ V}$ DC（ATmega8A） |
| **GPIO 数量** | 23 条可编程 I/O 线 |
| **模拟外设** | 6 通道（DIP）/ 8 通道（TQFP）10 位 ADC |
| **硬件串行** | 1x USART、1x 主/从 SPI、1x 字节导向两线 I2C（TWI） |

## 引脚图（DIP-28 封装）

```
                            ┌───┴───┐
       (低电平有效) RESET 1│ 1   28│ PC5 (ADC5 / SCL)
             (RXD) PD0 2│       │27 PC4 (ADC4 / SDA)
             (TXD) PD1 3│       │26 PC3 (ADC3)
            (INT0) PD2 4│       │25 PC2 (ADC2)
            (INT1) PD3 5│ATmega8│24 PC1 (ADC1)
         (XCK/T0) PD4 6│ DIP-28│23 PC0 (ADC0)
                   VCC 7│       │22 GND (AGND)
                   GND 8│       │21 AREF
     (XTAL1/TOSC1) PB6 9│       │20 AVCC
     (XTAL2/TOSC2) PB7 10│      │19 PB5 (SCK)
              (T1) PD5 11│       │18 PB4 (MISO)
            (AIN0) PD6 12│       │17 PB3 (MOSI / OC2)
            (AIN1) PD7 13│       │16 PB2 (SS / OC1B)
            (ICP1) PB0 14│       │15 PB1 (OC1A)
                            └───────┘
```

## 比较：ATmega8 与 ATmega328P

| 参数 | ATmega8 / ATmega8A | ATmega328P |
|---|---|---|
| **引脚 / 封装** | **相同 DIP-28** | 相同 DIP-28 |
| **Flash 存储器** | $8\text{ KB}$ | $32\text{ KB}$ |
| **SRAM** | $1\text{ KB}$（$1024\text{ B}$） | $2\text{ KB}$（$2048\text{ B}$） |
| **EEPROM** | $512\text{ Bytes}$ | $1024\text{ Bytes}$ |
| **PWM 输出** | 3 通道（Timer1 和 Timer2） | 6 通道（Timer0、Timer1、Timer2） |
| **引脚变化中断** | 仅限 INT0 / INT1 | 所有 23 个 GPIO 上的引脚变化中断 |

## 常见错误

- **假定有像 328P 那样的 6 个 PWM 通道：** ATmega8 只有 **3 个硬件 PWM 通道**（PB1/OC1A、PB2/OC1B 和 PB3/OC2）。ATmega8 上的 Timer0 缺少 PWM 模式。
- **现代 Arduino 草图的引导程序大小：** 经典 ATmega8 引导程序占用 $1\text{ KB}$ Flash，只给用户草图留下 $7\text{ KB}$。使用优化的 **MiniCore / Optiboot** 引导程序（仅 $512\text{ Bytes}$）以最大化可用草图内存。
- **内部 8MHz RC 与外部晶体的熔丝配置：** 全新出厂 ATmega8 芯片配置为内部 1MHz 时钟。在面包板上焊接 16MHz 晶体时，请相应设置低熔丝字节（`lfuse`）。

## 注释

- **Arduino 内核支持：** 通过开源 **MiniCore** 包在现代 Arduino IDE 中完全支持。
