## 概述

**APA102**（由 Adafruit 以 **DotStar** 品牌销售）是一种独立可寻址的 RGB LED 光源，在 5050 SMD 封装中集成了 CMOS 控制 IC。

与无处不在的 WS2812B（NeoPixel）不同——后者依赖严格的单线 $800\text{ kHz}$ 时序协议，需要微秒级精确的位操作，并会在 8 位 MCU 上禁用中断——APA102 使用标准的双线 **SPI 协议（时钟与数据）**。这允许高达 **20 MHz** 的传输速率，可实现高速 PWM 调光（19.2 kHz PWM 速率，而 WS2812B 为 400 Hz），并且在由 Raspberry Pi Linux 等非实时操作系统驱动时不存在时序敏感性。

## 快速参考

| | |
|---|---|
| **电源电压（`VCC`）** | 4.5 V 至 5.5 V DC（标称 5.0 V） |
| **协议** | 双线 SPI（串行时钟 `CKI`、串行数据 `SDI`） |
| **最大 SPI 时钟速率** | 最高 20 MHz |
| **内部 PWM 频率** | 19.2 kHz（无闪烁的高速视觉暂留） |
| **色彩深度** | 24 位 RGB（每通道 8 位）+ 5 位全局亮度（32 级） |
| **最大电流消耗** | 100% 全白时每颗 LED 约 60 mA（$V_{CC} = 5.0\text{V}$） |

## 引脚排列与连接器

```pinout
module
```

APA102 LED 集成在灯带或点阵上，引出 4 线接口：

| 引线 | 线缆颜色 | 名称 | 类型 | 说明 |
|---|---|---|---|---|
| 1 | 红色 | `VCC` | 电源 | 电源电压（+5.0 V DC） |
| 2 | 绿色 / 黄色 | `CKI` / `CI` | 数字输入 | 串行时钟输入 |
| 3 | 蓝色 / 白色 | `SDI` / `DI` | 数字输入 | 串行数据输入 |
| 4 | 黑色 | `GND` | 电源 | 接地（0 V） |

*（LED 灯带远端的信号输出标记为 `CKO` 和 `SDO`，用于级联到下一段灯带）。*

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 4.5 | 5.0 | 5.5 | V | DC |
| 逻辑输入电压 | $V_{IN}$ | -0.5 | 5.0 | $V_{CC}+0.5$| V | `CKI`、`SDI` 引脚 |
| 最大时钟频率 | $f_{CLK}$ | — | 15.0 | 20.0 | MHz | SPI 总线时钟 |
| 内部 PWM 速率 | $f_{PWM}$ | — | 19.2 | — | kHz | LED 电流调制速率 |
| 红色 LED 峰值波长 | $\lambda_R$ | 620 | 625 | 630 | nm | 亮度约 400 mcd |
| 绿色 LED 峰值波长 | $\lambda_G$ | 520 | 522.5 | 525 | nm | 亮度约 1200 mcd |
| 蓝色 LED 峰值波长 | $\lambda_B$ | 465 | 467.5 | 470 | nm | 亮度约 300 mcd |

## 数据帧结构与 SPI 协议

APA102 LED 灯带的完整数据帧由 3 个不同部分组成：

1. **起始帧：** 32 个零位（`0x00 0x00 0x00 0x00`）。
2. **LED 数据帧（每颗 LED 4 字节）：**
   - **字节 0：** `111` + 5 位全局亮度（`0xE0` | `0x00`–`0x1F`）。
   - **字节 1：** 蓝色亮度（`0x00`–`0xFF`）。
   - **字节 2：** 绿色亮度（`0x00`–`0xFF`）。
   - **字节 3：** 红色亮度（`0x00`–`0xFF`）。
3. **结束帧：** $\lceil \frac{N}{2} \rceil$ 位高电平（`0xFF`）脉冲（或 $N$ 个时钟脉冲），用于将剩余位通过内部移位寄存器推送到长灯带上的最后一颗 LED（$N = \text{LED 数量}$）。

```
[Start Frame 4B] -> [LED 1: 4B] -> [LED 2: 4B] ... -> [LED N: 4B] -> [End Frame]
```

## 接线

| APA102 引线 | → | Arduino / MCU | Raspberry Pi | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V 电源 | 5V 电源 | **不要用 MCU 的 5V 引脚为长灯带供电** |
| `GND` | | GND | GND | 必须共地 |
| `CKI`（时钟） | | 数字 D13（SCK） | GPIO 11（SPI0_SCLK）| 硬件或软件 SPI 时钟 |
| `SDI`（数据）  | | 数字 D11（MOSI）| GPIO 10（SPI0_MOSI）| 硬件或软件 SPI 数据 |

> [!WARNING]
> 大电流供电风险：
> - 60 颗 APA102 LED 的灯带在全白亮度下电流高达 **3.6 A**（$60\text{ mA} \times 60 = 3600\text{ mA}$）。
> - 务必使用外部 5V DC 大电流电源，并对长度超过 2 米的灯带在两端注入电源，以防止铜箔压降（这会导致尾端颜色偏红）。

## 示例

```cpp
#include <Adafruit_DotStar.h>
#include <SPI.h>

#define NUMPIXELS 30 // 灯带中的 LED 数量

// 硬件 SPI 设置（使用 SPI MOSI 与 SCK 引脚）
Adafruit_DotStar strip(NUMPIXELS, DOTSTAR_BRG);

void setup() {
  strip.begin(); // 初始化引脚为输出
  strip.setBrightness(80); // 设置全局亮度（0 至 255）
  strip.show(); // 关闭所有 LED
}

void loop() {
  // 让一个蓝点在灯带上追逐
  for(int i=0; i<NUMPIXELS; i++) {
    strip.setPixelColor(i, 0x0000FF); // 蓝色（0xRRGGBB）
    strip.show();
    delay(30);
    strip.setPixelColor(i, 0); // 关闭
  }
}
```

## 常见错误

- **未将地与 MCU 连接：** 只连接外部 5V 电源而未将外部 `GND` 连接到 MCU 的 `GND`，会导致严重的数据损坏和闪烁。
- **混淆 RGB 与 BGR 字节顺序：** 不同厂商的 APA102 LED 使用不同的内部字节序列（`DOTSTAR_BGR`、`DOTSTAR_RGB` 或 `DOTSTAR_BRG`）。如果颜色错位，请在软件中调整颜色顺序参数。

## 备注

- **APA102 与 WS2812B 对比：** APA102 使用 $19.2\text{ kHz}$ 内部 PWM（适用于高速摄影/录像和视觉暂留棒，无闪烁），而 WS2812B 的 PWM 为 $400\text{ Hz}$。
