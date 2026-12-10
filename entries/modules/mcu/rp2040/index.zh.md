## 概述

**RP2040** 是由 Raspberry Pi Ltd 设计制造的旗舰级定制微控制器 IC。它为 **Raspberry Pi Pico**、**Pico W**、Adafruit Feather RP2040、SparkFun Thing Plus 以及数百款商用键盘和音频合成器提供动力，配备运行于 **$133\text{ MHz}$** 的**双核 32 位 ARM Cortex-M0+ 处理器**。

RP2040 的突出之处在于其 **$264\text{ KB}$ 多 bank SRAM**、原生 **USB 1.1 主机与设备控制器**（支持通过 USB 拖放 UF2 引导加载），以及开创性的**可编程 I/O（PIO）**子系统——8 个独立状态机可执行用户汇编代码来模拟硬件协议（VGA 视频输出、DVI/HDMI、I2S 音频、WS2812 LED 时序以及自定义并行接口），从而完全卸载主 CPU 核心的负担。

## 快速参考

| | |
|---|---|
| **CPU 架构** | 双核 ARM Cortex-M0+，$133\text{ MHz}$（灵活时钟最高可达 $250\text{ MHz}+$） |
| **SRAM 存储器** | $264\text{ KB}$，位于 6 个独立 SRAM bank 中 |
| **外部 Flash（XIP）** | 支持最高 $16\text{ MB}$ 的外部 QSPI NOR Flash，带 XIP 缓存 |
| **封装** | 56 引脚 QFN（$7 \times 7\text{ mm}$），带外露 ePad |
| **可编程 I/O（PIO）**| 分布在 2 个 PIO 块中的 8 个状态机 |
| **USB 接口** | 集成带内部 PHY 的 USB 1.1 控制器（主机与设备） |
| **I/O 与模拟** | 30 个 GPIO 引脚、4 通道 12 位 ADC（$500\text{ kSPS}$） |
| **DMA 控制器** | 12 通道 DMA 控制器 |
| **引导程序** | 内置 ROM USB 大容量存储引导程序（UF2 拖放） |

## 引脚排列（Raspberry Pi Pico 板型规格）

交互式示意图显示的是 **Raspberry Pi Pico 板的 40 个边缘引脚**，而不是裸 RP2040 的 56 引脚 QFN 封装。Pico 引出了 RP2040 全部 30 个用户 GPIO 中的 26 个。复用功能以及底部三个 SWD 焊盘请参见[官方 Pico 引脚图](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008309-DS-1-Pico-R3-A4-Pinout.pdf?disposition=inline)。

```pinout
module
```


```
                       ┌─────────────┐
        (GP0/UART0 TX) [ GP0     VBUS] （5V USB 输入）
        (GP1/UART0 RX) [ GP1    VSYS ] （1.8V-5.5V 主电源输入）
                       [ GND     GND ]
                 (GP2) [ GP2    3V3_EN] （3.3V 稳压器使能）
                 (GP3) [ GP3    3V3_OUT] （3.3V 电源输出）
        (GP4/I2C0 SDA) [ GP4    ADC_VREF]
        (GP5/I2C0 SCL) [ GP5    GP28 ] （ADC2）
                       [ GND    AGND ]
                 (GP6) [ GP6    GP27 ] （ADC1）
                 (GP7) [ GP7    GP26 ] （ADC0）
        (GP8/SPI0 RX)  [ GP8    RUN  ] （复位引脚）
        (GP9/SPI0 CS)  [ GP9    GP22 ]
                       [ GND     GND ]
        (GP10/SPI0 SCK)[ GP10   GP21 ]
        (GP11/SPI0 TX) [ GP11   GP20 ]
        (GP12/I2C1 SDA)[ GP12   GP19 ] （SPI1 TX）
        (GP13/I2C1 SCL)[ GP13   GP18 ] （SPI1 SCK）
                       [ GND     GND ]
                (GP14) [ GP14   GP17 ] （SPI1 CS）
                (GP15) [ GP15   GP16 ] （SPI1 RX）
                       └─────────────┘
```

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 核心电压 | $V_{DD}$ | 1.05 | 1.10 | 1.20 | V | 内部 LDO 稳压 |
| I/O 电压 | $IOVDD$ | 1.8 | 3.3 | 3.6 | V | GPIO 电源轨 |
| 活动核心电流 | $I_{RUN}$ | — | 18 | 30 | mA | 双核在 133 MHz 下均活动 |
| 休眠功耗电流 | $I_{dorm}$| — | 0.18 | 1.0 | mA | 时钟关闭 |
| GPIO 输出驱动电流| $I_{OH/OL}$| 2 | 4 / 8 | 12 | mA | 可编程 2/4/8/12mA |
| ADC 采样率 | $f_{SAMP}$| — | 500 | — | kSPS | 12 位 ENOB = 8.7 位 |

## 接线（裸 RP2040 最小芯片实现）

用裸 RP2040 IC 设计自定义 PCB 需要：
1. **QSPI Flash IC：** 将 Winbond `W25Q16`（$2\text{ MB}$）或 `W25Q128`（$16\text{ MB}$）连接到 QSPI 引脚。
2. **晶体振荡器：** 将 $12.000\text{ MHz}$ 晶体连接到 `XIN` 与 `XOUT`，并配 $27\text{ pF}$ 负载电容。
3. **去耦电容：** 在所有 `DVDD`、`IOVDD` 和 `ADC_AVDD` 电源引脚上放置 $100\text{ nF}$ 陶瓷电容。

## 示例（MicroPython 双核代码）

```python
import time
import _thread
from machine import Pin

led = Pin(25, Pin.OUT)

# 在核心 1 上独立运行的任务
def core1_task():
    while True:
        print("Hello from RP2040 Core 1!")
        time.sleep(2)

# 启动核心 1 线程
_thread.start_new_thread(core1_task, ())

# 在核心 0 上运行的主循环
while True:
    led.toggle()
    time.sleep(0.5)
```

## 常见错误

- **通过 `RUN` 复位：** 将 `RUN` 拉低即可复位 Pico。Pico 片上有一个约 50 kΩ 的上拉电阻，因此正常使用开发板时无需外部上拉。
- **忘记在 USB D+/D- 上加 33 欧姆串联终端电阻：** 内部 USB PHY 需要在 `USB_DP` 和 `USB_DM` 线上加 $27\ \Omega \dots 33\ \Omega$ 的外部串联电阻，以保证 USB 1.1 信号完整性。

## 备注

- **RP2040 与 STM32F103 与 ESP32 对比：** RP2040 提供 $264\text{ KB}$ RAM 与 PIO 状态机；STM32F103 提供 $20\text{ KB}$ RAM；ESP32 增加了 Wi-Fi/蓝牙。
