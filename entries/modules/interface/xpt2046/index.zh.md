## 概述

**XPT2046** 是由深圳 XPT 生产的四线电阻式触摸屏控制器 IC（与 Texas Instruments ADS7843 / ADS7846 完全引脚兼容）。它通常预焊接在 2.4 英寸、2.8 英寸、3.2 英寸和 3.5 英寸彩色 TFT LCD 模块的背面（例如 ILI9341、ST7789 或 HX8357 显示屏），将电阻玻璃面板上的机械触摸压力转换为精确的数字 X、Y 屏幕坐标。

XPT2046 集成了 12 位逐次逼近寄存器（SAR）ADC、内部 $2.5\text{V}$ 电压基准、低导通电阻的内部 MOSFET 开关（$R_{ON} \approx 5\ \Omega$）以及同步 **SPI 接口（最高 2.5 MHz）**，此外还提供一个低电平有效的**触摸中断输出（`T_IRQ`）**，当触控笔或手指按压屏幕时会拉低。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 5.5 V DC（标称 3.3 V） |
| **接口** | SPI（模式 0,0，最高 2.5 MHz） |
| **兼容触摸面板** | 四线电阻式触摸面板（$X^+, X^-, Y^+, Y^-$） |
| **ADC 分辨率** | 12 位（每个轴 0 至 4,095 个数字计数） |
| **最大采样率** | 每秒 125,000 次采样（125 kSPS） |
| **辅助通道** | 电池电压测量（`VBAT`）+ 温度传感器 |
| **中断输出（`T_IRQ`）**| 低电平有效开漏输出（屏幕接触期间为低电平） |
| **工作电流** | 活动状态 $350\ \mu\text{A}$ / 掉电模式 $1.0\ \mu\text{A}$ |

## 引脚排列（TSSOP-16 封装与 TFT 模块排针）

```pinout
module
```

```
             ┌───┴───┐
          X+ ─┤ 1   16├─ DCLK
          Y+ ─┤ 2   15├─ CS
          X- ─┤ 3   14├─ DIN (MOSI)
          Y- ─┤ 4   13├─ BUSY
         GND ─┤ 5   12├─ DOUT (MISO)
        VBAT ─┤ 6   11├─ PENIRQ (T_IRQ)
         AUX ─┤ 7   10├─ VREF
         VCC ─┤ 8    9├─ VCC
             └───────┘
```

| 引脚标签 | 名称 | 类型 | 说明 |
|---|---|---|---|
| `T_CLK` / `DCLK`| `DCLK` | 数字输入 | SPI 时钟输入（最高 2.5 MHz） |
| `T_CS` / `CS`  | `CS` | 数字输入 | 低电平有效的 SPI 片选 |
| `T_DIN` / `MOSI`| `DIN` | 数字输入 | SPI 串行数据输入 |
| `T_DO` / `MISO` | `DOUT` | 数字输出 | SPI 串行数据输出 |
| `T_IRQ` | `PENIRQ`| 数字输出 | 低电平有效的触摸中断引脚（触摸时为低电平） |
| `X+`, `X-`, `Y+`, `Y-`| 模拟引脚 | 模拟 I/O | 连接到四线电阻玻璃面板 |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.7 | 3.3 | 5.5 | V | DC |
| 活动电源电流 | $I_{CC}$ | — | 350 | 500 | µA | 以 125 kSPS 连续转换 |
| 掉电电流 | $I_{pd}$ | — | 1.0 | 3.0 | µA | `PENIRQ` 已使能 |
| ADC 分辨率 | $Res_{ADC}$| — | 12 | — | bits | 输出 0 至 4095 原始计数 |
| 最大 SPI 时钟频率 | $f_{CLK}$ | 0 | — | 2.5 | MHz | SPI 模式 0,0 |
| 内部驱动 MOSFET $R_{ON}$| $R_{ON}$ | — | 5 | 8 | Ω | 面板驱动开关电阻 |

## 控制命令字节格式

要启动一次 12 位 ADC 转换，主机 MCU 需通过 SPI 发送一个 8 位控制字节：

- **第 7 位：** 起始位（必须为 `1`）。
- **第 6–4 位：** 通道选择（`101` = X 位置，`001` = Y 位置，`011` = $Z_1$ 触摸压力，`100` = $Z_2$ 触摸压力）。
- **第 3 位：** 分辨率（`0` = 12 位模式，`1` = 8 位模式）。
- **第 2 位：** SER/$\bar{DFR}$ 模式（`0` = 差分基准，`1` = 单端基准）。
- **第 1–0 位：** 掉电模式（`00` = 低功耗并使能 `PENIRQ`）。

### 命令字节表

| 轴 / 通道 | 二进制命令字节 | 十六进制值 |
|---|---|---|
| 读取 X 位置 | `11010000` | `0xD0` |
| 读取 Y 位置 | `10010000` | `0x90` |
| 读取 $Z_1$ 触摸压力 | `10110000` | `0xB0` |

## 接线（带触摸的 ILI9341 SPI TFT）

| TFT 触摸引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 3.3V / 5V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `T_CLK` | | 数字 D13（共用 SPI SCK） | GPIO 18 | 共用的 SPI 时钟线 |
| `T_DIN` (MOSI)| | 数字 D11（共用 SPI MOSI）| GPIO 23 | 共用的 SPI MOSI 线 |
| `T_DO` (MISO) | | 数字 D12（共用 SPI MISO）| GPIO 19 | 共用的 SPI MISO 线 |
| `T_CS` | | 数字 D4 | GPIO 14 | **专用触摸 CS 引脚** |
| `T_IRQ` | | 数字 D2 | GPIO 27 | 触摸中断线 |

## 示例（Arduino `XPT2046_Touchscreen` 库）

```cpp
#include <SPI.h>
#include <XPT2046_Touchscreen.h>

#define CS_PIN  4
#define TIRQ_PIN 2

// 在 CS_PIN 4 上初始化 XPT2046，并在 TIRQ_PIN 2 上使用硬件中断
XPT2046_Touchscreen ts(CS_PIN, TIRQ_PIN);

void setup() {
  Serial.begin(115200);
  ts.begin();
  ts.setRotation(1); // 设置方向以匹配 TFT 屏幕的旋转
  Serial.println("XPT2046 Touch Controller Ready");
}

void loop() {
  if (ts.touched()) {
    TS_Point p = ts.getPoint();

    Serial.print("Touch Detected! Raw X: "); Serial.print(p.x);
    Serial.print(" | Raw Y: "); Serial.print(p.y);
    Serial.print(" | Pressure Z: "); Serial.println(p.z);
  }
  delay(100);
}
```

## 常见错误

- **超过 2.5 MHz 的 SPI 时钟频率：** XPT2046 的 SPI 接口额定最高 **2.5 MHz**。如果与高速 TFT 显示驱动器（例如以 40 MHz 运行的 ILI9341）共用 SPI 总线，MCU 在拉低 `T_CS` 期间必须将 SPI 时钟频率降至 $\le 2.5\text{ MHz}$。
- **将原始 ADC 计数与像素坐标混淆：** XPT2046 返回的是 12 位原始 ADC 值（$~200 \dots 3800$）。需在代码中使用两点校准将原始坐标映射到屏幕像素尺寸（$320 \times 240$）。

## 备注

- **XPT2046 与 FT6236 对比：** XPT2046 通过 SPI 处理电阻式单点触摸面板；FT6236 通过 $I^2C$ 处理电容式多点触摸玻璃面板。
