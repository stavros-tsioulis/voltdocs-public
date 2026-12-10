## 概述

**BME688** 是 Bosch Sensortec 制造的四合一数字环境传感器。它采用 $3.0 \times 3.0\text{ mm}$ 8 引脚 LGA 封装，通过 $I^2C$ 或 SPI 集成了**气体**、**大气压**、**相对湿度**和**环境温度**的独立传感器。

作为热门 BME680 的 AI 增强继任者，BME688 升级了金属氧化物（MOX）气体传感器，可自定义多段加热曲线。搭配 Bosch 的 **BSEC 2.0（Bosch Software Environmental Cluster）** AI 软件套件和 **BME AI Studio**，该传感器可以训练机器学习模型，以检测特定气体成分、食物腐败、森林火灾烟雾、挥发性有机物（VOC）、挥发性硫化物（VSC）以及室内空气质量（IAQ 0–500 指数）。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 的转接板） |
| **IC 供电电压（`VDD`）** | 1.71 V 至 3.6 V DC（标称 1.8 V 或 3.3 V） |
| **接口** | $I^2C$（最高 3.4 MHz）与 3 线 / 4 线 SPI（最高 10 MHz） |
| **默认 $I^2C$ 地址** | `0x77`（`SDO` 引脚接 3.3V 为高） |
| **备用 $I^2C$ 地址** | `0x76`（`SDO` 引脚接 GND 为低） |
| **传感器** | MOX 气体、大气压、湿度、温度 |
| **空气质量输出** | 空气质量指数（IAQ 0–500）、$\text{eCO}_2$（ppm）、bVOCe（$\text{ppm}$） |
| **工作电流** | $3.9\text{ mA}$（气体加热器工作）/ 睡眠 $0.15\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

转接模块提供 6 引脚 0.1"（2.54 mm）排针或 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `SCL` / `SCK` | 数字输入 | $I^2C$ 串行时钟 / SPI 时钟 |
| 4 | `SDA` / `SDI` | 数字输入 / 输出 | $I^2C$ 串行数据 / SPI 串行数据输入 |
| 5 | `SDO` / `ADR` | 数字输出 | SPI 数据输出 / $I^2C$ 地址选择（低 = `0x76`，高 = `0x77`） |
| 6 | `CS` | 数字输入 | SPI 片选（高电平 = $I^2C$ 模式，低电平 = SPI 模式） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 工作电源电流 | $I_{CC}$ | — | 3.9 | 12.0 | mA | 气体传感器加热器工作 |
| 睡眠电流 | $I_{sleep}$ | — | 0.15 | 1.0 | µA | 睡眠模式 |
| 温度范围 | $T_{range}$ | -40 | — | 85 | °C | $25^\circ\text{C}$ 时精度 $\pm 0.5^\circ\text{C}$ |
| 压力范围 | $P_{range}$ | 300 | — | 1100 | hPa | 绝对精度 $\pm 0.6\text{ hPa}$ |
| 湿度范围 | $H_{range}$ | 0 | — | 100 | % RH | 精度 $\pm 3\%\text{ RH}$ |
| 气体传感器响应时间 | $t_{gas}$ | — | $<1$ | — | s | 对 VOC 气体阶跃变化的响应 |

## BSEC 2.0 AI 算法输出

使用 Bosch 预编译的 **BSEC 2.0** 固件库时：

- **IAQ 指数（0–500）：** 0–50（优）、51–100（良）、101–150（轻度污染）、151–200（中度污染）、201–300（重度污染）、301–500（严重污染）。
- **$\text{eCO}_2$ 等效值（ppm）：** 400 ppm 至 5000+ ppm 估算值。
- **bVOCe 等效值（ppm）：** 呼气 VOC 等效浓度。
- **AI 分类置信度：** 针对自定义训练的气体特征（例如咖啡与香草、新鲜食物与变质食物）给出百分比置信度（0–100%）。

## 接线

| BME688 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CS`  | | 3.3V / 5V | 3.3V | **拉高以进入 $I^2C$ 模式** |

## 示例（Arduino BSEC 2.0 库）

```cpp
#include <Wire.h>
#include "bsec2.h"

Bsec2 bsec;

void newDataCallback(const bme68xData data, const bsecOutputs outputs, Bsec2 bsec) {
  if (!outputs.nOutputs) return;

  for (uint8_t i = 0; i < outputs.nOutputs; i++) {
    const bsecData output = outputs.output[i];
    if (output.sensor_id == BSEC_OUTPUT_IAQ) {
      Serial.print("IAQ Index: "); Serial.print(output.signal);
      Serial.print(" (Accuracy: "); Serial.print(output.accuracy); Serial.println(")");
    } else if (output.sensor_id == BSEC_OUTPUT_CO2_EQUIVALENT) {
      Serial.print("eCO2: "); Serial.print(output.signal); Serial.println(" ppm");
    } else if (output.sensor_id == BSEC_OUTPUT_RAW_TEMPERATURE) {
      Serial.print("Temperature: "); Serial.print(output.signal); Serial.println(" °C");
    }
  }
}

void setup() {
  Serial.begin(115200);
  Wire.begin();

  bsecSensor sensorList[] = {
    BSEC_OUTPUT_IAQ,
    BSEC_OUTPUT_CO2_EQUIVALENT,
    BSEC_OUTPUT_RAW_TEMPERATURE
  };

  if (!bsec.begin(BME68X_I2C_ADDR_HIGH, Wire)) {
    Serial.println("BME688 BSEC init failed! Check wiring.");
    while (1);
  }

  bsec.updateSubscription(sensorList, ARRAY_LEN(sensorList), BSEC_SAMPLE_RATE_LP);
  bsec.attachCallback(newDataCallback);
  Serial.println("BME688 BSEC initialized successfully.");
}

void loop() {
  bsec.run();
}
```

## 常见错误

- **在 $I^2C$ 模式下让 `CS` 悬空：** 把 `CS` 拉到 3.3V 高电平可让 IC 锁定在 $I^2C$ 模式；`CS` 悬空会使它随机掉入 SPI 模式。
- **自热偏移：** 内部 MOX 气体加热器会加热传感器硅片封装，带来 $+1.5^\circ\text{C}$ 至 $+2.5^\circ\text{C}$ 的温度偏置。BSEC 软件会自动减去这一偏置。

## 备注

- **BME688 与 BME680、BME280 对比：** BME280 测量温度/湿度/压力（无气体）；BME680 增加基本 VOC 气体检测；BME688 增加可自定义的多段加热曲线和 BME AI Studio 机器学习。
