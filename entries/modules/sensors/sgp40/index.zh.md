## 概述

**SGP40** 是 Sensirion 制造的数字挥发性有机化合物（VOC）气体传感器。它采用 $2.44 \times 2.44\text{ mm}$ 6 引脚 DFN 封装，面向室内空气净化器、HVAC 通风风扇和智能家居空气质量监测器设计。

SGP40 基于 Sensirion 具抗硅氧烷能力的 **CMOSens MOX（金属氧化物）**技术，可检测空气传播的有机化学物质、溶剂、油漆、清洁剂、人体呼气排放物和香烟烟雾。配合 Sensirion 的 **VOC 指数算法**，它通过 $I^2C$（**`0x59`**）输出连续的 **VOC 指数（$0\text{ to }500$）**，其中 **100** 代表正常清洁环境空气基线。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（扩展板含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 1.7 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$ 快速模式（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x59` |
| **目标气体** | 挥发性有机化合物（VOC / 溶剂 / 酒精 / 烟雾） |
| **VOC 指数范围** | $0\text{ to }500$（$100 = \text{Clean Air Baseline}$，$>200 = \text{Polluted Air}$） |
| **预热时间** | 10 秒快速预热 |
| **加热器功耗** | 平均工作电流 $2.6\text{ mA}$ |
| **睡眠电流** | 睡眠模式 $3.0\ \mu\text{A}$ |

## 引脚图

```pinout module
```

扩展板排针与 STEMMA QT / Qwiic 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 2.6 | 3.5 | mA | 连续采样状态 |
| 睡眠电流 | $I_{sd}$ | — | 3.0 | 10.0 | µA | 软件睡眠模式 |
| VOC 指数分辨率 | $Res_{VOC}$| — | 1 | — | Index units | 范围 0 至 500 |
| 响应时间（$T_{90}$） | $t_{90}$ | — | < 10 | — | s | VOC 浓度阶跃变化 |
| 重复性 | $Rep$ | — | $\pm 5$ | — | Index units | 在 100 指数基线 |

## VOC 指数算法与温度补偿

SGP40 的原始输出是 16 位 **SRAW_VOC** 计数（$0\dots 65535$）。将该值与环境温度和相对湿度一起传入 Sensirion C++ / Python VOC 算法，可生成归一化的 **VOC 指数**：

- **VOC 指数 = 100：** 清洁环境空气基线（自适应自动归零）。
- **VOC 指数 100 – 200：** 轻度 VOC 存在（烹饪、香水）。
- **VOC 指数 200 – 500：** 严重 VOC 污染（油漆、溶剂、浓烟）。

## 接线

| SGP40 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_SGP40 库）

```cpp
#include <Wire.h>
#include "Adafruit_SGP40.h"

Adafruit_SGP40 sgp;

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit SGP40 VOC Sensor Test");

  if (!sgp.begin()) {
    Serial.println("SGP40 sensor not found! Check I2C wiring.");
    while (1);
  }

  Serial.println("SGP40 Initialized. Waiting 10s for warm-up...");
  delay(10000);
}

void loop() {
  // 读取原始 VOC 计数
  uint16_t sraw = sgp.measureRaw();
  
  // 计算 VOC 指数（0 至 500），默认 25°C / 50% RH 补偿
  int32_t voc_index = sgp.measureVocIndex();

  Serial.print("Raw SRAW_VOC: "); Serial.print(sraw);
  Serial.print(" | VOC Index: "); Serial.println(voc_index);

  delay(1000);
}
```

## 常见错误

- **将 VOC 指数解释为绝对 PPM/PPB：** SGP40 输出的是相对最近 24 小时基线的**相对 VOC 指数（0 至 500）**，并不输出 PPM 或 PPB 的绝对浓度。
- **忘记 I²C 地址 `0x59`：** 与 SGP30（`0x58`）不同，SGP40 使用 $I^2C$ 地址 **`0x59`**。

## 注释

- **SGP40 与 SGP30 与 SGP41：** SGP30 测量 $eCO_2$ 和 $TVOC$；SGP40 测量 $VOC\ Index$；SGP41 同时测量 $VOC\ Index$ 和 $NO_x\ Index$。
