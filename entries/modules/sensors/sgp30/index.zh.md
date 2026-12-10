## 概述

**SGP30** 是 Sensirion 为室内空气质量（IAQ）应用设计的数字多像素金属氧化物（MOX）气体传感器。它在 $2.45 \times 2.45\text{ mm}$ DFN 封装内的单个芯片上集成四个敏感元件，通过 $I^2C$ 输出经校准的总挥发性有机化合物（TVOC，单位 ppb）和等效二氧化碳（$\text{eCO}_2$，单位 ppm）测量值。

SGP30 采用 Sensirion 的 *CMOSens* 技术和专有动态基线补偿算法，可抵抗长期硅氧烷污染和传感器漂移。它广泛用于智能家居空气净化器、HVAC 通风系统、ESPHome 节点和室内环境监测器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带板载 1.8V LDO 的扩展板） |
| **IC 电源电压（`VDD`）** | 1.62 V 至 1.98 V DC（标称 1.8 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **$I^2C$ 地址** | `0x58`（固定） |
| **$\text{eCO}_2$ 测量范围** | 400 ppm 至 60,000 ppm |
| **TVOC 测量范围** | 0 ppb 至 60,000 ppb |
| **测量速率** | 1.0 Hz（每秒 1 次测量） |
| **活动电流消耗** | 1.8V 时 48.2 mA（连续加热器运行） |

## 引脚图

```pinout
module
```

标准 4 引脚 0.1"（2.54 mm）排针或 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟（1.8V 逻辑；模块含电平转换器） |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据（1.8V 逻辑；模块含电平转换器） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 1.8V LDO 的电源轨 |
| 工作电流 | $I_{CC}$ | — | 48.2 | 55.0 | mA | 活动加热与测量 |
| 睡眠电流 | $I_{sleep}$ | — | 2.0 | 10.0 | µA | 低功耗睡眠 |
| $\text{eCO}_2$ 范围 | $eCO_2$ | 400 | — | 60000 | ppm | 等效 $\text{CO}_2$ |
| TVOC 范围 | $TVOC$ | 0 | — | 60000 | ppb | 总挥发性有机化合物 |
| 采样率 | $f_{sample}$ | — | 1.0 | — | Hz | 建议采样间隔 |
| 基线持久性 | $t_{base}$ | — | 12 | 24 | hours | 基线保存间隔 |
| 工作温度 | $T_{opr}$ | -40 | — | 85 | °C | 环境空气 |

## $I^2C$ 命令与协议

SGP30 使用 16 位命令字（地址 `0x58`）：

| 命令（16 位） | 名称 | 说明 |
|---|---|---|
| `0x2003` | `IAQ_init` | 初始化 IAQ 测量算法与基线 |
| `0x2008` | `IAQ_measure` | 触发 TVOC 与 $\text{eCO}_2$ 读数（返回 6 字节：2B $\text{eCO}_2$ + CRC，2B TVOC + CRC） |
| `0x2015` | `get_baseline` | 读取当前算法基线值（保存到 EEPROM） |
| `0x201E` | `set_baseline` | 启动时恢复已保存的基线值 |
| `0x2061` | `set_humidity` | 写入绝对湿度值（$\text{g/m}^3$）用于补偿 |

## 接线

| SGP30 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 1.8V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例

```cpp
#include <Wire.h>
#include "Adafruit_SGP30.h"

Adafruit_SGP30 sgp;

void setup() {
  Serial.begin(115200);
  Serial.println("SGP30 test");

  if (!sgp.begin()) {
    Serial.println("Sensor not found :(");
    while (1);
  }
  Serial.print("Found SGP30 serial #");
  Serial.print(sgp.serialnumber[0], HEX);
  Serial.print(sgp.serialnumber[1], HEX);
  Serial.println(sgp.serialnumber[2], HEX);
}

void loop() {
  if (!sgp.IAQmeasure()) {
    Serial.println("Measurement failed");
    return;
  }
  Serial.print("TVOC: "); Serial.print(sgp.TVOC); Serial.print(" ppb	");
  Serial.print("eCO2: "); Serial.print(sgp.eCO2); Serial.println(" ppm");

  delay(1000);
}
```

## 常见错误

- **未以 1.0 Hz 轮询：** SGP30 内部基线算法要求严格每 1 秒调用一次 `IAQmeasure()`。不规则轮询会扭曲 TVOC 和 $\text{eCO}_2$ 读数。
- **断电丢失基线：** 在 `IAQ_init()` 后的前 15 秒内，传感器输出固定假读数（400 ppm $\text{eCO}_2$ / 0 ppb TVOC）。连续运行 12 小时后，应用代码应将基线（`get_baseline`）保存到非易失闪存，并在重启时恢复（`set_baseline`）。
- **用 3.3V 或 5V 给裸 SGP30 IC 供电：** 裸 SGP30 IC 严格额定 1.8V。只有裸芯片需外部 1.8V 稳压器；扩展板已在板载处理。

## 注释

- **SGP30 与 CCS811：** SGP30 具有更宽的测量范围（最高 60,000 ppm 对 8,192 ppm）和更快的基线收敛。
