## 概述

**TMP117** 是 Texas Instruments 制造的 16 位高精度数字温度传感器。它设计符合 ASTM E1112 和 ISO 80601 医用温度计标准，在 $-20^\circ\text{C}$ 至 $+50^\circ\text{C}$ 范围内提供前所未有的 **$\pm 0.1^\circ\text{C}$** 精度，且无需用户校准。

TMP117 具有 **$0.0078125^\circ\text{C}$** 分辨率（每 LSB $1/128^\circ\text{C}$）、可追溯至 NIST 标准的 100% 出厂校准、超低功耗（1 Hz 活动占空比时 $3.5\ \mu\text{A}$）以及 $I^2C$ 通信，用于临床体温计、精密环境监测、冷链物流和 ESPHome 环境节点。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 1.8 V 至 5.5 V DC |
| **接口** | $I^2C$ / SMBus（最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x48`（`ADD0` 引脚接 GND） |
| **可配置地址** | 4 个地址（`0x48` GND、`0x49` VCC、`0x4A` SDA、`0x4B` SCL） |
| **精度（$-20^\circ\text{C}$ 至 $+50^\circ\text{C}$）**| 最大 $\pm 0.1^\circ\text{C}$ |
| **精度（$-40^\circ\text{C}$ 至 $+100^\circ\text{C}$）**| 最大 $\pm 0.2^\circ\text{C}$ |
| **分辨率** | 16 位（每 LSB $0.0078125^\circ\text{C}$） |
| **医疗标准** | 符合 ASTM E1112 与 ISO 80601-2-56 临床规范 |
| **工作电流** | 1 Hz 占空比时 $3.5\ \mu\text{A}$ / 关断 $150\text{ nA}$ |

## 引脚图

```pinout
module
```

扩展板排针与 STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（+1.8 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `ADD0` | 数字输入 | $I^2C$ 地址选择引脚 |
| 6 | `ALERT` | 数字输出 | 可编程高/低电平有效温度报警输出 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 1.8 | 3.3 / 5.0 | 5.5 | V | DC |
| 温度精度（医疗）| $T_{acc1}$ | -0.1 | $\pm 0.05$ | +0.1 | °C | $-20^\circ\text{C} \le T \le +50^\circ\text{C}$ |
| 温度精度（全范围） | $T_{acc2}$ | -0.3 | $\pm 0.15$ | +0.3 | °C | $-55^\circ\text{C} \le T \le +150^\circ\text{C}$ |
| 温度分辨率 | $T_{res}$ | — | 0.0078125| — | °C/LSB | 16 位二进制补码 |
| 转换时间（默认 8 倍） | $t_{conv}$ | — | 15.5 | 17.5 | ms | 内置 8 样本平均 |
| 电源电流（活动） | $I_{active}$| — | 135 | 175 | µA | 连续转换状态 |
| 电源电流（1 Hz 占空） | $I_{avg}$ | — | 3.5 | 6.0 | µA | 1 Hz 转换并睡眠 |

## 数据格式与数学

温度寄存器（`0x00`）返回 16 位二进制补码有符号整数：

$$ \text{Temperature } (^\circ\text{C}) = \text{Raw 16-bit Signed Integer} \times 0.0078125^\circ\text{C} $$

$$ \text{Temperature } (^\circ\text{C}) = \frac{\text{Raw 16-bit Signed Integer}}{128} $$

## 接线

| TMP117 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Adafruit_TMP117 库）

```cpp
#include <Wire.h>
#include <Adafruit_TMP117.h>
#include <Adafruit_Sensor.h>

Adafruit_TMP117 tmp117;

void setup() {
  Serial.begin(115200);
  while (!Serial) delay(10);

  Serial.println("Adafruit TMP117 High-Precision Temp Sensor Test");

  if (!tmp117.begin(0x48)) { // 默认地址 0x48
    Serial.println("Failed to find TMP117 chip! Check wiring.");
    while (1);
  }

  Serial.println("TMP117 found!");
}

void loop() {
  sensors_event_t temp;
  tmp117.getEvent(&temp);

  Serial.print("High-Precision Temperature: ");
  Serial.print(temp.temperature, 4); // 打印 4 位小数
  Serial.println(" °C");

  delay(1000);
}
```

## 常见错误

- **主机 PCB / MCU 的热传导：** 将 TMP117 放在发热元件（微控制器、线性稳压器、功率 LED）附近会使热量通过铜地平面传导，使环境温度读数偏移 $+1^\circ\text{C}$ 至 $+3^\circ\text{C}$。请在传感器封装周围使用 PCB 热隔离槽（空气槽）。
- **读取原始整数而未除以比例：** LSB 分辨率为 $0.0078125^\circ\text{C}$（$1/128$）。请将原始 16 位有符号整数除以 `128.0` 以得到摄氏度。

## 注释

- **TMP117 与 DS18B20 与 BME280：** TMP117 提供医疗级 $\pm 0.1^\circ\text{C}$ 精度（DS18B20 为 $\pm 0.5^\circ\text{C}$，BME280 为 $\pm 0.5^\circ\text{C}$）。
