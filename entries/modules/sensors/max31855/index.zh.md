## 概述

**MAX31855** 是由 Maxim Integrated（Analog Devices）制造的冷端补偿热电偶转数字转换器。它设计用于连接 K 型（以及 J、N、R、S、T、E 变体）热电偶，可在窑炉、3D 打印机热端、烤箱和汽车排气系统中测量 **$-270^\circ\text{C}$ 至 $+1372^\circ\text{C}$** 的极端温度。

MAX31855 集成了 14 位有符号 ADC、内部冷端温度补偿传感器、热电偶开路/短路故障检测以及只读 **SPI 接口（最高 5 MHz）**，通过 32 位 SPI 遥测帧以 $0.25^\circ\text{C}$ 的分辨率步进输出温度数据。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（扩展板包含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 3.0 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | SPI 只读（3 线接口：`CS`、`SCK`、`SO` / `MISO`） |
| **支持的热电偶** | K 型（Chromel-Alumel）标准变体（`MAX31855K`） |
| **探头温度范围**| $-270^\circ\text{C}\text{ to }+1372^\circ\text{C}$ |
| **ADC 分辨率** | 14 位有符号（LSB 分辨率 $0.25^\circ\text{C}$） |
| **冷端范围与精度**| $-40^\circ\text{C}\text{ to }+125^\circ\text{C}$（精度 $\pm 2.0^\circ\text{C}$） |
| **故障检测** | 检测热电偶开路、对地短路和对 VCC 短路 |

## 引脚图

```pinout module
```

扩展板模块 5 引脚排针与 2 引脚螺钉接线端子：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `DO` / `SO` | 数字输出 | SPI 串行数据输出（MISO） |
| 4 | `CS` | 数字输入 | 低电平有效 SPI 片选 |
| 5 | `CLK` / `SCK` | 数字输入 | SPI 串行时钟 |
| `+` / `-` | 螺钉端子 | 模拟输入 | 热电偶引线端子（黄色 = `+`，红色 = `-`） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 1.5 | 2.5 | mA | SPI 时钟活动 |
| 热电偶精度 | $T_{err}$ | -2.0 | $\pm 2.0$ | +2.0 | °C | 探头温度 $0^\circ\text{C} \dots 700^\circ\text{C}$ |
| ADC 分辨率 | $Res_{ADC}$| — | 14 | — | bits | 有符号 14 位输出（$0.25^\circ\text{C}$ 步进） |
| SPI 时钟频率 | $f_{CLK}$ | 0 | — | 5.0 | MHz | 只读 SPI 传输 |
| 转换时间 | $t_{conv}$ | — | 100 | 140 | ms | 转换间隔 |

## 32 位 SPI 遥测帧结构

当 `CS` 拉低时，32 位数据在 `SCK` 的下降沿从 `SO` 移出：

- **位 31–18（14 位）：** 热电偶 14 位有符号温度数据（分辨率 $0.25^\circ\text{C}$）。
- **位 16：** 故障标志（$1 = \text{Fault present}$）。
- **位 15–4（12 位）：** 内部冷端参考温度数据（分辨率 $0.0625^\circ\text{C}$）。
- **位 2：** 对 $V_{CC}$ 短路的故障标志。
- **位 1：** 对 GND 短路的故障标志。
- **位 0：** 开路（热电偶断开）故障标志。

### 温度计算（$^\circ\text{C}$）

$$ \text{Thermocouple Temp } (^\circ\text{C}) = \frac{\text{Bits 31..18 Signed 14-Bit Integer}}{4.0} $$

## 接线

| MAX31855 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `CS`  | | 数字 D10 | GPIO 5 | SPI 片选 |
| `DO` (MISO) | | 数字 D12 | GPIO 19 | SPI MISO / 数据输出 |
| `CLK` (SCK) | | 数字 D13 | GPIO 18 | SPI 时钟 |

## 示例（Adafruit_MAX31855 库）

```cpp
#include <SPI.h>
#include "Adafruit_MAX31855.h"

#define MAXDO   19
#define MAXCS   5
#define MAXCLK  18

// 软件 SPI 初始化
Adafruit_MAX31855 thermocouple(MAXCLK, MAXCS, MAXDO);

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit MAX31855 Thermocouple Test");
  delay(500);
}

void loop() {
  double c = thermocouple.readCelsius();

  if (isnan(c)) {
    uint8_t e = thermocouple.readError();
    if (e & MAX31855_FAULT_OPEN) Serial.println("FAULT: Thermocouple is OPEN (Disconnected)!");
    if (e & MAX31855_FAULT_SHORT_GND) Serial.println("FAULT: Thermocouple shorted to GND!");
    if (e & MAX31855_FAULT_SHORT_VCC) Serial.println("FAULT: Thermocouple shorted to VCC!");
  } else {
    Serial.print("Probe Temperature: "); Serial.print(c); Serial.println(" °C");
  }

  delay(1000);
}
```

## 常见错误

- **K 型导线极性接反：** K 型热电偶引线使用 ANSI 颜色代码（**黄色 = 正极 `+`**，**红色 = 负极 `-`**）。将红色接到 `+` 会导致探头加热时温度读数下降。
- **接地型热电偶探头的短路问题：** 标准无绝缘金属编织热电偶可能会与接地的金属框架短路，触发 `SHORT TO GND` 故障位。请使用带绝缘护套的探头。

## 备注

- **MAX31855 与 MAX6675、MAX31856 对比：** MAX6675 较旧（仅 0°C 至 1024°C）；MAX31855 支持负温度（-270°C 至 +1372°C）；MAX31856 通过 SPI 写命令支持所有热电偶类型（K、J、N、R、S、T、E、B）。
