## 概述

**ATtiny85** 是 Microchip Technology（Atmel）制造的著名低功耗 8 位 AVR RISC 微控制器 IC。它采用超紧凑的 **8 引脚 DIP 封装（DIP-8）**，是微型 DIY 电子项目、可穿戴设备、钥匙扣和 Digispark USB 开发板的首选 MCU。

尽管封装极小，ATtiny85 仍具有 **$8\text{ KB}$ 闪存**、**$512\text{ Bytes}$ SRAM**、**$512\text{ Bytes}$ EEPROM**、4 通道 10 位 ADC、高速 64MHz PWM 定时器以及内部 $8\text{ MHz} \dots 16\text{ MHz}$ 校准 RC 振荡器，无需任何外部晶振或支持元件即可运行。

## 快速参考

| | |
|---|---|
| **CPU 架构** | 8 位 AVR RISC |
| **封装** | 8 引脚 DIP（ATtiny85-20PU）/ 8 引脚 SOIC / Digispark 模块 |
| **最大时钟频率** | $20\text{ MHz}$（默认内部 $8\text{ MHz}$ 或 $16\text{ MHz}$ PLL） |
| **存储器构成** | $8\text{ KB}$ 闪存、$512\text{ B}$ SRAM、$512\text{ B}$ EEPROM |
| **工作电压（`VCC`）**| 2.7 V 至 5.5 V DC（ATtiny85V 为 1.8 V） |
| **GPIO 线路** | 6 引脚（`PB0` 至 `PB5`，含 `PB5` 复位引脚） |
| **PWM 与定时器** | 2 个定时器、4 个 PWM 通道（高速 64MHz PLL 定时器） |
| **模拟输入** | 4 通道 10 位 ADC（`ADC0` 至 `ADC3`） |
| **串行硬件接口** | USI（用于 $I^2C$ 与 SPI 的通用串行接口） |

## 引脚图（DIP-8 封装）

```pinout
ic
```


```
                       ┌───┴───┐
     (PCINT5/RESET) PB5 ─┤ 1   8 ├─ VCC (+2.7V 至 +5.5V)
    (PCINT3/ADC3)   PB3 ─┤ 2   7 ├─ PB2 (SCK/SCL/ADC1)
    (PCINT4/ADC2)   PB4 ─┤ 3   6 ├─ PB1 (MISO/DO/PWM1)
                    GND ─┤ 4   5 ├─ PB0 (MOSI/SDA/PWM0)
                       └───────┘
```

| 引脚 | 名称 | 主要功能 | Arduino 引脚映射 |
|---|---|---|---|
| 1 | `PB5` | `/RESET`、ADC3、PCINT5 | 复位引脚（引脚 5） |
| 2 | `PB3` | ADC3、PCINT3、XTAL1 | 物理引脚 2（模拟 A3） |
| 3 | `PB4` | ADC2、PCINT4、XTAL2、PWM | 物理引脚 3（模拟 A2、PWM） |
| 4 | `GND` | 地参考（0V） | 地 |
| 5 | `PB0` | MOSI、SDA、AREF、PWM0 | 数字引脚 0（PWM / $I^2C$ SDA） |
| 6 | `PB1` | MISO、DO、PWM1 | 数字引脚 1（PWM / SPI MISO） |
| 7 | `PB2` | SCK、SCL、ADC1 | 数字引脚 2（模拟 A1 / $I^2C$ SCL） |
| 8 | `VCC` | 正电源输入（+2.7V 至 +5.5V DC） | 电源轨 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.7 | 5.0 | 5.5 | V | 标准 ATtiny85-20PU |
| 活动电源电流 | $I_{CC}$ | — | 300 | 800 | µA | $V_{CC} = 3.0\text{V}, f_{CLK} = 1\text{MHz}$ |
| 掉电电流 | $I_{pd}$ | — | 0.1 | 1.0 | µA | $V_{CC} = 3.0\text{V}, T_A = 25^\circ\text{C}$ |
| 内部校准时钟| $f_{RC}$ | 7.3 | 8.0 | 8.7 | MHz | 内部 RC 振荡器 |
| GPIO 输出灌/拉电流 | $I_{IO}$ | -40 | — | +40 | mA | 每引脚绝对最大值 |

## 最小电路（内部 8MHz 时钟——无需任何外部元件）

```
        +5V DC 电源
           │
        [引脚 8：VCC] ─── [ 0.1µF 电容 ] ─── GND
           │
        [引脚 1：PB5/RESET] ─── [ 10kΩ 电阻 ] ─── +5V
           │
        [引脚 6：PB1] ─── [ 220Ω 电阻 ] ─── (LED) ─── GND
```

## 使用 Arduino Uno 作为 ISP 烧录 ATtiny85

1. 打开 Arduino IDE $\to$ **示例** $\to$ **11.ArduinoISP** $\to$ 上传到 Arduino Uno。
2. 在 Arduino IDE 中安装 **ATTinyCore** 板级支持包。
3. 选择开发板：**ATtiny25/45/85**，处理器：**ATtiny85**，时钟：**Internal 8 MHz**。

| Arduino Uno（ISP 编程器） | → | ATtiny85 DIP 引脚 |
|---|---|---|
| `5V` | | 引脚 8（`VCC`） |
| `GND` | | 引脚 4（`GND`） |
| `Digital 10` | | 引脚 1（`PB5 / RESET`） |
| `Digital 11` | | 引脚 5（`PB0 / MOSI`） |
| `Digital 12` | | 引脚 6（`PB1 / MISO`） |
| `Digital 13` | | 引脚 7（`PB2 / SCK`） |

## 示例（Arduino ATTinyCore 闪烁代码）

```cpp
// 在 ATtiny85 上，PB1 对应 Arduino 引脚 1
const int ledPin = 1; 

void setup() {
  pinMode(ledPin, OUTPUT);
}

void loop() {
  digitalWrite(ledPin, HIGH);
  delay(1000);
  digitalWrite(ledPin, LOW);
  delay(1000);
}
```

## 常见错误

- **禁用 RESET 引脚（`RSTDISBL` 熔丝）：** 通过 `RSTDISBL` 熔丝将 `PB5` 重新编程为普通 GPIO 会永久禁用串行 ISP 编程。恢复芯片需要高压串行编程（HVSP）。
- **忘记 `PB0` 和 `PB1` 被 Digispark USB 引导程序占用：** 在 Digispark 板上，`PB3` 和 `PB4` 连接到 USB $D+/D-$ 上拉线。

## 注释

- **ATtiny85 系列：** ATtiny25（$2\text{KB}$ 闪存）、ATtiny45（$4\text{KB}$ 闪存）、**ATtiny85（$8\text{KB}$ 闪存）**。
