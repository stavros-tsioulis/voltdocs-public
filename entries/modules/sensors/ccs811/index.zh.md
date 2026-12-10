## 概述

**CCS811** 是 ams OSRAM 生产的超低功耗数字金属氧化物（MOX）气体传感器，用于监测室内空气质量（IAQ）。它集成了微热板传感器元件和专用的 8 位微控制器，后者处理原始传感器电阻值并计算总挥发性有机物（TVOC，单位为十亿分之一，ppb）和等效二氧化碳（$\text{eCO}_2$，单位为百万分之一，ppm）。

CCS811 通过 $I^2C$ 通信，支持输入环境温度和湿度补偿值（来自 BME280 或 HDC1080 等外部传感器）以改善基线稳定性。它被广泛应用于家庭自动化系统、空气净化器、ESPHome 节点和室内环境监测仪中。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 LDO 的转接模块） |
| **芯片供电电压（`VDD`）** | 1.8 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x5A`（`ADDR` 引脚为低 / 未连接） |
| **备用 $I^2C$ 地址** | `0x5B`（`ADDR` 引脚接高至 `VCC`） |
| **$\text{eCO}_2$ 测量范围** | 400 ppm 至 8192 ppm |
| **TVOC 测量范围** | 0 ppb 至 1187 ppb |
| **功耗模式** | 模式 0（空闲）、模式 1（1s）、模式 2（10s）、模式 3（60s）、模式 4（250ms） |
| **工作电流** | 26 mA（模式 1 连续测量）/ 1.2 mA（模式 3 低功耗） |

## 引脚分布

```pinout
module
```

转接模块提供 7 针或 8 针 0.1"（2.54 mm）排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `WAK` / `WAKE` | 数字输入 | 低电平有效的唤醒引脚（**必须接 GND** 才能启用 $I^2C$） |
| 6 | `INT` | 数字输出 | 低电平有效的中断输出（有新数据时拉低） |
| 7 | `RST` / `RESET` | 数字输入 | 低电平有效的硬件复位引脚（不使用时拉高至 $V_{CC}$） |
| 8 | `ADD` / `ADDR` | 数字输入 | $I^2C$ 地址选择（低 = `0x5A`，高 = `0x5B`） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 3.3V 稳压器的模块 |
| 工作电流（模式 1） | $I_{mode1}$ | — | 26 | 30 | mA | 1 秒脉冲测量间隔 |
| 工作电流（模式 3） | $I_{mode3}$ | — | 1.2 | 2.0 | mA | 60 秒脉冲测量间隔 |
| $\text{eCO}_2$ 测量范围 | $eCO_2$ | 400 | — | 8192 | ppm | 基于 VOC 的等效 $\text{CO}_2$ |
| TVOC 测量范围 | $TVOC$ | 0 | — | 1187 | ppb | 总挥发性有机物 |
| 初始老化时间 | $t_{burnin}$ | 48 | — | — | hours | 建议的初始老化时间 |
| 预热时间 | $t_{warmup}$ | 20 | — | — | minutes | 冷启动后的预热时间 |
| 工作温度 | $T_{opr}$ | -5 | — | 50 | °C | 环境工作温度 |

## 寄存器映射

| 地址 | 寄存器 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| `0x00` | `STATUS` | 读 | `0x00` | 状态寄存器（位 3：`DATA_READY`，位 4：`APP_VALID`） |
| `0x01` | `MEAS_MODE` | 读/写 | `0x00` | 测量模式与中断控制 |
| `0x02` | `ALG_RESULT_DATA` | 读 | — | 4 字节负载：$\text{eCO}_2$（字节 0–1）、TVOC（字节 2–3） |
| `0x05` | `ENV_DATA` | 写 | — | 用于温度和相对湿度补偿的 4 字节负载 |
| `0xF4` | `APP_START` | 写 | — | 写入以从引导程序切换到应用模式 |
| `0xFF` | `SW_RESET` | 写 | — | 复位序列（`0x11 0xE5 0x72 0x8A`） |

## 接线

| CCS811 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块板载 LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `WAKE` | | GND | GND | **连接到 GND** 以启用 $I^2C$ 通信 |
| `RESET` | | 5V | 3.3V | 接至 $V_{CC}$ 或悬空（内部上拉） |

> [!WARNING]
> `WAKE` 引脚悬空的风险：
> - `WAKE` 引脚为低电平有效。若悬空或接至 $V_{CC}$，板载 MCU 将保持超低功耗睡眠状态，**不会响应 $I^2C$ 地址 `0x5A`**。
> - 务必始终将 `WAKE` 连接到 `GND`（或通过 MCU GPIO 控制）。

## 示例

```cpp
#include <Wire.h>
#include "Adafruit_CCS811.h"

Adafruit_CCS811 ccs;

void setup() {
  Serial.begin(115200);
  Serial.println("Initializing CCS811 Air Quality Sensor...");

  if (!ccs.begin(0x5A)) {
    Serial.println("Failed to start CCS811! Ensure WAKE pin is connected to GND.");
    while (1);
  }

  // Wait for sensor to become ready
  while (!ccs.available());
  Serial.println("CCS811 ready.");
}

void loop() {
  if (ccs.available()) {
    if (!ccs.readData()) {
      Serial.print("CO2: ");
      Serial.print(ccs.geteCO2());
      Serial.print(" ppm | TVOC: ");
      Serial.print(ccs.getTVOC());
      Serial.println(" ppb");
    } else {
      Serial.println("Error reading CCS811 data!");
    }
  }
  delay(1000);
}
```

## 常见错误

- **让 `WAKE` 悬空：** 除非 `WAKE` 接地，否则传感器会忽略所有 $I^2C$ 命令。
- **将 $\text{eCO}_2$ 与真正的 NDIR $\text{CO}_2$ 混为一谈：** CCS811 假设人体呼吸与 VOC 相关，通过测量氢气和挥发性有机气体浓度来估算等效 $\text{CO}_2$（$\text{eCO}_2$）。它不含 NDIR 光学吸收池，在无人环境中无法准确测量纯 $\text{CO}_2$。
- **跳过初始 48 小时老化：** MOX 传感器材料需要经历初始电阻稳定过程。上电后的前 48 小时内读数会出现漂移。
- **忘记温湿度补偿：** 向 `ENV_DATA` 提供实时温度和湿度值，可在环境变化时显著提高精度。

## 注意事项

- **CCS811 与 SGP30：** Sensirion SGP30 和 ams CCS811 是金属氧化物室内空气质量市场上的直接竞争对手。
