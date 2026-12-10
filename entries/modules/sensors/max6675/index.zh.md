## 概述

**MAX6675** 是 Maxim Integrated（Analog Devices）制造的经典冷端补偿 K 型热电偶转数字转换器 IC。它常见于低成本 3D 打印机热端套件（Marlin 固件）、陶瓷窑炉和 Arduino 电子套件中，可测量 **$0^\circ\text{C}$ 至 $+1024^\circ\text{C}$**（$32^\circ\text{F}$ 至 $1875^\circ\text{F}$）的高温。

MAX6675 集成 12 位模数转换器（ADC）、冷端补偿二极管、热电偶断路检测电路和简单的只读 **3 线 SPI 接口（`CS`、`SCK`、`SO`）**，可将热电偶微伏信号转换为 $0.25^\circ\text{C}$ 数字温度步进。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.0 V 至 5.5 V DC（标称 5.0 V） |
| **接口** | SPI 只读（3 线：`CS`、`SCK`、`SO` / `MISO`） |
| **支持的热电偶** | K 型（镍铬-镍硅） |
| **探头温度范围**| $0^\circ\text{C}\text{ to }+1024^\circ\text{C}$ |
| **ADC 分辨率** | 12 位（每 LSB 分辨率 $0.25^\circ\text{C}$） |
| **转换时间** | 每次采样最长 220 ms |
| **冷端补偿**| $-20^\circ\text{C}\text{ to }+85^\circ\text{C}$（精度 $\pm 3.0^\circ\text{C}$） |
| **热电偶断路检测**| 若探头断开，16 位 SPI 帧的位 2 置 1 |

## 引脚图

```pinout module
```

扩展板模块 5 引脚排针与 2 引脚螺钉端子：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.0 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SO` / `MISO` | 数字输出 | SPI 串行数据输出 |
| 4 | `CS` | 数字输入 | 低电平有效 SPI 片选 |
| 5 | `SCK` | 数字输入 | SPI 串行时钟 |
| `+` / `-` | 螺钉端子 | 模拟输入 | 热电偶引线端子（黄 = `+`，红 = `-`） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 3.0 | 5.0 | 5.5 | V | DC |
| 活动电源电流 | $I_{CC}$ | — | 0.7 | 1.5 | mA | 连续转换 |
| 冷端温度误差 | $T_{CJ\_err}$| -3.0 | $\pm 3.0$ | +3.0 | °C | $T_{ambient} = 25^\circ\text{C}$ |
| 热电偶转换 | $T_{conv}$ | 0 | — | 1024 | °C | 满量程读数 |
| LSB 分辨率 | $LSB_{temp}$| — | 0.25 | — | °C | $1/4^\circ\text{C}$ |
| 转换时间 | $t_{conv}$ | — | 170 | 220 | ms | 两次转换的间隔 |

## 16 位 SPI 遥测协议

要读取数据，将 `CS` 拉低并在 `SCK` 上提供 16 个时钟脉冲：

- **位 15：** 哑符号位（始终为 `0`）。
- **位 14–3（12 位）：** **热电偶 12 位无符号温度数据（每 LSB $0.25^\circ\text{C}$）。**
- **位 2：** 热电偶断路检测标志（$1 = \text{Probe Disconnected}$，$0 = \text{Normal}$）。
- **位 1：** 器件 ID 位（始终为 `0`）。
- **位 0：** 三态缓冲标志。

### 温度计算（$^\circ\text{C}$）

$$ \text{Temperature } (^\circ\text{C}) = \frac{\text{Raw 16-bit Word } \gg 3}{4.0} $$

## 接线

| MAX6675 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `CS`  | | 数字 D10 | GPIO 5 | SPI 片选 |
| `SO`（MISO） | | 数字 D12 | GPIO 19 | SPI 数据输出 |
| `SCK`（CLK）  | | 数字 D13 | GPIO 18 | SPI 时钟 |

## 示例（MAX6675 Arduino 库）

```cpp
#include "max6675.h"

int thermoSO  = 12; // MISO
int thermoCS  = 10; // CS
int thermoCLK = 13; // SCK

MAX6675 thermocouple(thermoCLK, thermoCS, thermoSO);

void setup() {
  Serial.begin(9600);
  Serial.println("MAX6675 Thermocouple Test");
  delay(500); // 等待 MAX6675 芯片稳定
}

void loop() {
  float tempC = thermocouple.readCelsius();
  float tempF = thermocouple.readFahrenheit();

  if (isnan(tempC)) {
    Serial.println("MAX6675 Error: Thermocouple probe disconnected!");
  } else {
    Serial.print("Probe Temp: "); Serial.print(tempC); Serial.print(" °C | ");
    Serial.print(tempF); Serial.println(" °F");
  }

  // MAX6675 转换时间要求两次读取之间延时 250ms
  delay(300);
}
```

## 常见错误

- **轮询快于 220 ms：** MAX6675 的 ADC 需要 **$220\text{ ms}$** 完成一次转换。以快于 4 Hz 的频率轮询 SPI 接口会使 IC 返回重复的旧温度读数。
- **负温度测量失败：** MAX6675 无法测量低于 $0^\circ\text{C}$ 的温度。零下温度监测（如冷库遥测）请使用 MAX31855 或 MAX31856。

## 注释

- **MAX6675 与 MAX31855：** MAX6675 测量 $0^\circ\text{C}$ 至 $+1024^\circ\text{C}$；MAX31855 测量 $-270^\circ\text{C}$ 至 $+1372^\circ\text{C}$。
