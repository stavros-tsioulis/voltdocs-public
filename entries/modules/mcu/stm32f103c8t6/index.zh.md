## 概述

**STM32F103C8T6** 是由 STMicroelectronics 制造的 32 位 ARM Cortex-M3 微控制器 IC。它以高达 **$72\text{ MHz}$** 的时钟速度运行，是广受欢迎的低成本 **"Blue Pill"** 开发板的幕后核心，该开发板广泛用于机器人、3D 打印机控制板（Klipper/Marlin）、电机驱动器和工业自动化设备。

它配备 **$64\text{ KB}$ 的 Flash 存储器**（实际常为 $128\text{ KB}$）、**$20\text{ KB}$ 的 SRAM**、原生 **USB 2.0 全速设备控制器**、两个 12 位 ADC、CAN 2.0B 接口以及多个 USART、SPI 和 $I^2C$ 外设，以 8 位的价格提供 32 位 ARM 性能。

## 快速参考

| | |
|---|---|
| **CPU 内核** | ARM 32 位 Cortex-M3 RISC 处理器 |
| **最大时钟频率** | $72\text{ MHz}$（1.25 DMIPS/MHz） |
| **Flash 存储器** | $64\text{ KB}$（中等容量器件上为 $128\text{ KB}$） |
| **SRAM** | $20\text{ KB}$ |
| **工作电压（`VDD`）** | 2.0 V 至 3.6 V DC（标称 3.3 V） |
| **封装** | 48 引脚 LQFP（$7 \times 7\text{ mm}$）/ "Blue Pill" PCB |
| **ADC 外设** | 2x 12 位 ADC（10 个复用通道，$1\ \mu\text{s}$ 转换） |
| **通信总线** | 1x USB 2.0 FS、1x CAN 2.0B、3x USART、2x SPI、2x $I^2C$ |
| **调试接口** | SWD（通过 ST-Link V2 的串行线调试）与 JTAG |

## 引脚排列（Blue Pill 开发板）

以下为 [STM32-base Blue Pill 开发板](https://stm32-base.org/boards/STM32F103C8T6-Blue-Pill) 所记录的连接器位置。两个边缘排针与 SWD 排针分别列出。其他 Blue Pill 变体可能有所不同；接线前请核对自己板上的丝印。

### 边缘排针 1

```pinout
edge1
```

| 位置 | 信号 |
|---|---|
| 1 | `VBAT` |
| 2 | `PC13` |
| 3 | `PC14` |
| 4 | `PC15` |
| 5 | `PA0` |
| 6 | `PA1` |
| 7 | `PA2` |
| 8 | `PA3` |
| 9 | `PA4` |
| 10 | `PA5` |
| 11 | `PA6` |
| 12 | `PA7` |
| 13 | `PB0` |
| 14 | `PB1` |
| 15 | `PB10` |
| 16 | `PB11` |
| 17 | `NRST` |
| 18 | `3.3V` |
| 19 | `GND` |
| 20 | `GND` |

### 边缘排针 2

```pinout
edge2
```

| 位置 | 信号 |
|---|---|
| 1 | `3.3V` |
| 2 | `GND` |
| 3 | `5V` |
| 4 | `PB9` |
| 5 | `PB8` |
| 6 | `PB7` |
| 7 | `PB6` |
| 8 | `PB5` |
| 9 | `PB4` |
| 10 | `PB3` |
| 11 | `PA15` |
| 12 | `PA12` |
| 13 | `PA11` |
| 14 | `PA10` |
| 15 | `PA9` |
| 16 | `PA8` |
| 17 | `PB15` |
| 18 | `PB14` |
| 19 | `PB13` |
| 20 | `PB12` |

### SWD 排针

```pinout
swd
```

| 位置 | 信号 |
|---|---|
| 1 | `3.3V` |
| 2 | `PA13 / SWDIO` |
| 3 | `PA14 / SWCLK` |
| 4 | `GND` |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 工作电源电压| $V_{DD}$ | 2.0 | 3.3 | 3.6 | V | DC 供电 |
| 工作电流 | $I_{DD}$ | — | 36 | 50 | mA | 72 MHz 运行模式 |
| 停止模式电流 | $I_{stop}$| — | 15 | 24 | µA | 低功耗停止模式 |
| 待机模式电流 | $I_{stby}$| — | 2 | 3.4 | µA | 备份域供电 |
| GPIO 灌/拉电流| $I_{IO}$ | -25 | — | +25 | mA | 单个 GPIO 引脚 |
| ADC 转换时间 | $t_S$ | 1.0 | — | 17.1 | µs | 12 位分辨率 |

## 接线（ST-Link V2 SWD 编程连接）

编程 STM32F103C8T6 需要一个 **ST-Link V2** USB 适配器：

| ST-Link V2 适配器 | → | STM32F103C8T6（Blue Pill 排针） | 备注 |
|---|---|---|---|
| `3.3V` | | `3.3V` | 目标板电源输入 |
| `GND` | | `GND` | 公共地 |
| `SWDIO` | | `PA13`（`SWDIO`） | 串行线数据 IO |
| `SWCLK` | | `PA14`（`SWCLK`） | 串行线时钟 |

## 示例（STM32 的 Arduino 内核 - 闪烁 PC13 LED）

```cpp
// Blue Pill 上的板载绿色 LED 连接至 PC13（低电平点亮）
const int ledPin = PC13;

void setup() {
  pinMode(ledPin, OUTPUT);
  Serial.begin(115200);
  Serial.println("STM32F103C8T6 ARM Cortex-M3 Active!");
}

void loop() {
  digitalWrite(ledPin, LOW);  // 点亮 LED（低电平有效）
  delay(500);
  digitalWrite(ledPin, HIGH); // 熄灭 LED
  delay(500);
}
```

## 常见错误

- **指望通过 USB 使用出厂引导程序：** STM32F103C8 的系统存储器引导程序使用 PA9/PA10 上的 USART1，而不是 USB DFU。要使用该 ROM 引导程序，请将 `BOOT0` 置高。ST-Link 可以通过 SWD 编程而无需依赖 ROM 引导程序；USB 烧录则要求固件自身实现该功能。参见 [ST AN2606](https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf)。
- **向 3.3V 的 `VDD` 引脚施加 5.0V 电源：** 尽管 STM32F103 的许多 GPIO 引脚耐 5V，但主电源引脚（`VDD`）**必须**由 **3.3V DC** 供电。直接向 `VDD` 提供 5V 会损坏 MCU。

## 备注

- **STM32F103C8T6 与 ATmega328P 与 ESP32 对比：** STM32F103 提供带 USB 的 72MHz 32 位 ARM 处理能力；ATmega328P 为 16MHz 8 位 AVR；ESP32 为 240MHz 双核并带 Wi-Fi/蓝牙。
