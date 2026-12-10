## 概述

**Pimoroni Unicorn HAT** 是面向 Raspberry Pi 的 $8 \times 8$ RGB LED 点阵扩展板。它安装在标准 40 引脚 GPIO 排针上，在紧凑的 $65 \times 56\text{ mm}$ HAT 尺寸内集成 **64 颗表面贴装 WS2812B（NeoPixel）RGB LED**。

Unicorn HAT 通过单个硬件 PWM/DMA 通道（**GPIO 18**）驱动，每像素提供 24 位全 RGB 色彩控制（$16.7$ 百万色）。它广泛用于 Raspberry Pi 桌面状态显示、Moodlite 氛围灯、音频频谱可视化、CPU 负载监视器和 8 位复古像素艺术装置。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 5.0 V DC（直接由 Pi 40 引脚排针的 5V 电源轨供电） |
| **外形尺寸** | 标准 Raspberry Pi HAT 尺寸（$65 \times 56\text{ mm}$） |
| **点阵尺寸** | 8 列 $\times$ 8 行（共 64 颗 RGB LED） |
| **LED 类型** | WS2812B 可独立寻址智能 RGB LED |
| **色深** | 24 位 RGB（每通道 8 位 / 每色 256 级亮度） |
| **控制引脚** | GPIO 18（40 引脚排针的引脚 12；使用硬件 PWM0 / PCM） |
| **最大电流消耗** | 100% 全白亮度时约 2.0 A（软件中通常 200–400 mA） |

## 引脚图（Raspberry Pi 40 引脚 GPIO 排针）

```pinout
module
```

Unicorn HAT 连接到 Raspberry Pi 40 引脚排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 2, 4 | `5V` | 电源 | 由 Pi 5V 电源轨供电（+5.0 V DC） |
| 6, 9, 14, 20, 25, 30, 34, 39 | `GND` | 电源 | 地参考（0 V） |
| 12 | `GPIO 18` | 数字输出 | WS2812B 800 kHz 串行数据线（PWM0 通道） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{5V}$ | 4.8 | 5.0 | 5.25 | V | 由 Pi 5V 电源轨供电 |
| 静态电流 | $I_{idle}$| — | 60 | — | mA | 全部 64 颗 LED 关闭 |
| 最大电流消耗（全白）| $I_{max}$ | — | 2000 | 2500 | mA | 100% 亮度（64 x 60 mA） |
| 建议电流限制 | $I_{rec}$ | — | 400 | 600 | mA | 软限制为 50% 亮度 |
| 刷新率 | $FPS$ | 30 | 60 | 100 | fps | 通过 DMA 控制器驱动 |
| 串行数据频率 | $f_{DATA}$ | 750 | 800 | 850 | kHz | 单线 NRZ 时序 |

## 点阵坐标与软件布局

64 颗 LED 以蛇形矩阵排列，从像素 0（左上）到像素 63（右下）：

```
       (0,0) [ 0  1  2  3  4  5  6  7 ]
             [ 8  9 10 11 12 13 14 15 ]
             [16 17 18 19 20 21 22 23 ]
             [ .  .  .  .  .  .  .  . ]
       (7,7) [56 57 58 59 60 61 62 63 ]
```

## Python 软件安装与音频冲突

Pimoroni 提供官方 Python 库（`unicornhat`）：

```bash
sudo apt-get update
sudo apt-get install python3-pip
sudo pip3 install unicornhat
```

> [!WARNING]
> Raspberry Pi 模拟音频（3.5mm 插孔）冲突：
> - Unicorn HAT 上的 WS2812B LED 使用 **GPIO 18（PWM0）**。在 Raspberry Pi 上，GPIO 18 与板载 3.5mm 模拟耳机插孔的 PWM 音频电路共用。
> - 在运行 Unicorn HAT 时启用模拟音频播放会破坏 LED 数据流，造成无法控制的闪烁。请编辑 `/boot/config.txt` 并设置 `dtparam=audio=off` 以**禁用板载模拟音频**。

## Python 代码示例

```python
import unicornhat as unicorn
import time
import colorsys

print("Pimoroni Unicorn HAT 8x8 Test Script")

# 设置显示亮度（0.0 至 1.0）
unicorn.set_layout(unicorn.AUTO)
unicorn.rotation(0)
unicorn.brightness(0.5)

# 彩虹效果循环
i = 0.0
try:
    while True:
        i += 0.01
        for x in range(8):
            for y in range(8):
                # 计算彩虹 HSL 颜色
                hue = (x + y) / 16.0 + i
                r, g, b = [int(c * 255) for c in colorsys.hsv_to_rgb(hue % 1.0, 1.0, 1.0)]
                unicorn.set_pixel(x, y, r, g, b)
        
        unicorn.show()
        time.sleep(0.02)

except KeyboardInterrupt:
    print("
Turning off LEDs...")
    unicorn.off()
```

## 常见错误

- **在较弱的 Pi 电源上以 100% 亮度运行：** 全部 64 颗 LED 全白点亮时抽取高达 **2.0 A**，会造成 5V 电源电压跌落并触发 Raspberry Pi 欠压警告。请保持软件亮度 $\le 0.5$（`unicorn.brightness(0.5)`）。
- **忘记 DMA 访问需要 `sudo` 权限：** 访问硬件 PWM/DMA 内存寄存器需要 root 权限。请始终用 `sudo python3 script.py` 运行 Python 脚本。

## 注释

- **Unicorn HAT 与 Unicorn HAT HD：** 标准 Unicorn HAT 使用 $8 \times 8$ WS2812B LED；Unicorn HAT HD 使用 $16 \times 16$（256 颗 LED）高密度矩阵，通过 SPI 驱动。
