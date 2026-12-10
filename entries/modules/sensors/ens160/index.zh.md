## 概述

**ENS160** 是 ScioSense（原 ams OSRAM 环境传感器业务）生产的数字多气体室内空气质量（IAQ）传感器。它基于 TrueMEMS 技术，采用 **4 个独立的金属氧化物（MOX）微热板敏感元件**，对硅氧烷污染和化学中毒具有很高的抵抗力。

ENS160 通过内置的 ASIC 算法在内部处理原始 MOX 气体电阻数据，直接通过 $I^2C$ 或 SPI 输出三项经过校准的空气质量指标：
1. **空气质量指数（AQI 1–5）：** 依据德国 UBA 室内空气质量指南。
2. **总挥发性有机物（TVOC）：** $0\text{ 至 }65,000\text{ ppb}$。
3. **等效 $\text{CO}_2$（$\text{eCO}_2$）：** $400\text{ 至 }65,000\text{ ppm}$。

它被广泛应用于 SparkFun Qwiic、Adafruit STEMMA QT 和 ESPHome 环境节点中，用于暖通空调通风控制和智能家居空气监测。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 1.8V LDO 和电平转换的转接板） |
| **芯片供电电压（`VDD`）** | 1.71 V 至 1.98 V DC（标称 1.8 V） |
| **接口** | $I^2C$（最高 1.0 MHz）和 SPI（最高 10 MHz） |
| **默认 $I^2C$ 地址** | `0x53`（`ADDR` 引脚为高 / 未连接） |
| **备用 $I^2C$ 地址** | `0x52`（`ADDR` 引脚接低至 GND） |
| **空气质量指数（AQI）** | 1（优）至 5（不健康） |
| **TVOC 范围** | 0 ppb 至 65,000 ppb |
| **$\text{eCO}_2$ 范围** | 400 ppm 至 65,000 ppm |
| **预热时间** | 初始加热 3 分钟 / 基线完全稳定 1 小时 |

## 引脚分布

```pinout
module
```

转接模块排针与 STEMMA QT / Qwiic 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `SCL` / `SCLK` | 数字输入 | $I^2C$ 串行时钟 / SPI 时钟 |
| 4 | `SDA` / `MOSI` | 数字输入 / 输出 | $I^2C$ 串行数据 / SPI 数据输入 |
| 5 | `MISO` | 数字输出 | SPI 数据输出（SPI 模式下） |
| 6 | `CS` | 数字输入 | 片选（高 = $I^2C$ 模式，低 = SPI 模式） |
| 7 | `ADDR` | 数字输入 | $I^2C$ 地址选择（高 = `0x53`，低 = `0x52`） |
| 8 | `INT` | 数字输出 | 低电平有效的中断输出（数据就绪触发） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 工作供电电流 | $I_{CC}$ | — | 29.0 | 35.0 | mA | 4 个热板连续加热 |
| 低功耗电流 | $I_{lp}$ | — | 0.9 | — | mA | 低功耗脉冲模式 |
| 深度睡眠电流 | $I_{sleep}$ | — | 5 | — | µA | 复位状态 |
| TVOC 范围 | $TVOC$ | 0 | — | 65000 | ppb | 十亿分之一 |
| $\text{eCO}_2$ 范围 | $eCO_2$ | 400 | — | 65000 | ppm | 等效 $\text{CO}_2$ 估算值 |
| AQI 等级范围 | $AQI$ | 1 | — | 5 | — | 1 = 优，5 = 不健康 |
| 工作温度 | $T_{opr}$ | -40 | — | 85 | °C | 环境空气 |

## 温度与湿度补偿

ENS160 允许将当前环境温度（$T$，单位 $^\circ\text{C}$）和相对湿度（$RH$，单位 $\%$）写入补偿寄存器 **`0x13`** 和 **`0x15`**。输入实时的温度/湿度读数（来自搭配的 AHT20、SHT31 或 BME280 传感器）可确保在气候变化条件下获得最高精度：

$$ \text{Register } 0x13\text{ (Temp)} = (T_{C} + 273.15) \times 64 $$

$$ \text{Register } 0x15\text{ (RH)} = RH_{\%} \times 512 $$

## 接线

| ENS160 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 1.8V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CS`  | | 3.3V / 5V | 3.3V | **$I^2C$ 模式下需拉高** |

## 示例（ScioSense / SparkFun ENS160 库）

```cpp
#include <Wire.h>
#include "SparkFun_ENS160.h"

SparkFun_ENS160 myENS;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("ENS160 Multi-Gas Sensor Test");

  if (!myENS.begin(0x53)) { // Default address 0x53
    Serial.println("ENS160 not found! Check CS and ADDR pins.");
    while (1);
  }

  // Set operating mode to Standard In-Air Operation (0x02)
  myENS.setMode(ENS160_OPMODE_STD);
  Serial.println("ENS160 initialized. Warming up...");
}

void loop() {
  if (myENS.checkDataStatus()) {
    Serial.print("AQI Index (1-5): "); Serial.print(myENS.getAQI());
    Serial.print(" | TVOC: "); Serial.print(myENS.getTVOC()); Serial.print(" ppb");
    Serial.print(" | eCO2: "); Serial.print(myENS.getECO2()); Serial.println(" ppm");
  }

  delay(2000);
}
```

## 常见错误

- **让 `CS` 悬空：** 进行 $I^2C$ 操作时需将 `CS` 拉高至 3.3V。`CS` 悬空会使 IC 进入 SPI 模式。
- **在初始 3 分钟预热期间读取：** MOX 微热板在上电后需要 3 分钟才能达到工作温度（$200^\circ\text{C}\dots 400^\circ\text{C}$）。前 180 秒内的读数会显示 `WARMUP` 状态。

## 注意事项

- **ENS160 与 CCS811 及 SGP30 对比：** ENS160 具有 4 个独立的 MOX 热板（CCS811 只有 1 个），抗硅氧烷能力更强。
