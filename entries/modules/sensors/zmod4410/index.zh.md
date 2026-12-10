## 概述

**ZMOD4410** 是 Renesas Electronics（原 IDT）制造的软件可配置室内空气质量（IAQ）气体传感器平台。它在 $3.0 \times 3.0\text{ mm}$ LGA 封装内集成 MEMS 金属氧化物（MOX）气体敏感元件和信号调理 ASIC，可通过 $I^2C$ 总线测量总挥发性有机化合物（TVOC）和等效 $\text{CO}_2$（$\text{eCO}_2$）水平。

ZMOD4410 专为高抗硅氧烷污染能力设计，使用可配置加热器时序曲线来估算 IAQ 等级（1–5 级）、TVOC 浓度（$0\text{ to }10\text{ mg/m}^3$）以及乙醇/气味水平，广泛用于温控器、智能家电、HVAC 自动化和 Tasmota / ESP32 环境监测器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 1.8V/3.3V LDO 的扩展板） |
| **IC 电源电压（`VDD`）** | 1.7 V 至 3.6 V DC（标称 1.8 V 或 3.3 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x32`（固定） |
| **TVOC 范围** | $0.0\text{ mg/m}^3$ 至 $10.0\text{ mg/m}^3$ |
| **$\text{eCO}_2$ 范围** | 400 ppm 至 2000 ppm |
| **工作电流** | 平均 $10\text{ mA}$（活动加热）/ 睡眠 $0.2\ \mu\text{A}$ |

## 引脚图

```pinout
module
```

扩展板模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `RESET` | 数字输入 | 低电平有效硬件复位引脚（可选） |
| 6 | `INT` | 数字输出 | 低电平有效中断数据就绪引脚 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 10.0 | 14.0 | mA | 连续加热器循环 |
| 待机电流 | $I_{sb}$ | — | 0.2 | 1.0 | µA | 睡眠状态 |
| TVOC 范围 | $TVOC$ | 0.0 | — | 10.0 | $\text{mg/m}^3$ | 目标气体浓度 |
| $\text{eCO}_2$ 范围 | $eCO_2$ | 400 | — | 2000 | ppm | 等效 $\text{CO}_2$ 估计 |
| 预热时间 | $t_{warmup}$ | 60 | — | — | seconds | 首次上电预热 |
| 工作温度 | $T_{opr}$ | -40 | — | 65 | °C | 环境空气 |

## 软件架构与算法

与具有固定硬件寄存器的传感器不同，ZMOD4410 依赖 Renesas 的 C 软件固件库（或开源驱动算法移植）：

1. **加热器曲线执行：** 主机 MCU 发送 6 字节命令序列以触发内部微加热器分步曲线。
2. **ADC 测量：** 传感器在不同温度步骤下采样 MOX 薄膜电阻。
3. **固件算法：** MCU 从 $I^2C$ 寄存器 `0x07` 读取原始电阻字节，并执行 Renesas 的 IAQ 算法库以计算 TVOC（$\text{mg/m}^3$）、$\text{eCO}_2$（ppm）和 IAQ 指数（1–5）。

## 接线

| ZMOD4410 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 LDO 稳压器 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Tasmota / ESP32 配置）

```cpp
#include <Wire.h>

#define ZMOD4410_ADDR 0x32

void setup() {
  Serial.begin(115200);
  Wire.begin();

  // 检查 ZMOD4410 是否在 0x32 应答
  Wire.beginTransmission(ZMOD4410_ADDR);
  if (Wire.endTransmission() == 0) {
    Serial.println("ZMOD4410 detected on I2C address 0x32.");
  } else {
    Serial.println("ZMOD4410 not found. Check wiring.");
  }
}

void loop() {
  // 使用 ZMOD 算法库的主测量循环
  delay(2000);
}
```

## 常见错误

- **未使用 Renesas 软件库而尝试原始 I²C 读取：** ZMOD4410 输出原始 MOX 电阻数据；将这些原始值转换为 TVOC $\text{mg/m}^3$ 需要链接 Renesas 专有的编译算法库，或使用 Tasmota/ESPHome 的移植驱动。
- **暴露于硅酮蒸气：** 硅酮胶粘剂和密封剂会释放硅氧烷气体，永久污染金属氧化物传感器。

## 注释

- **ZMOD4410 与 SGP30 与 CCS811：** ZMOD4410 专为超低功耗应用和商用 HVAC 产品中的高抗硅氧烷能力而设计。
