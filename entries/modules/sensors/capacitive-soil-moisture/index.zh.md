## 概述

**电容式土壤湿度传感器（v1.2 / v2.0）** 是一款模拟土壤湿度探头，旨在解决传统电阻式土壤传感器（如 YL-69 / FC-28）电极快速氧化和电解腐蚀的问题。

该模块不向土壤通入直流电流，而是利用嵌入玻璃纤维 PCB 探头的绝缘铜箔走线构成一个共面电容元件。板载 555 定时器 IC（通常是低功耗 CMOS 的 TL555I 或 NE555）产生约 1.5 MHz 的高频方波。土壤湿度增加时，周围土壤的介电常数（$\epsilon_r$）显著上升（水 $\approx 80$，干土 $\approx 3-5$），从而改变电容值，并产生一个随湿度升高而反向降低的模拟输出电压。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.5 V DC |
| **输出信号** | 模拟直流电压（3.3V 供电时，湿润 $1.2\text{ V}$ 至干燥 $3.0\text{ V}$） |
| **工作电流** | 约 5 mA |
| **检测原理** | 高频电容介电测量 |
| **探头尺寸** | 98 mm × 23 mm（插入深度约 70 mm） |
| **连接器** | 3 针 PH2.0 或 0.1"（2.54 mm）排针 |

## 端子

```pinout
module
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `GND` | 电源 | 地（0 V） |
| 2 | `VCC` | 电源 | 供电电压（+3.3 V 至 +5.5 V DC） |
| 3 | `AOUT` | 模拟输出 | 与土壤含水量成反比的模拟电压 |

## 电气规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | 直流供电 |
| 工作电流 | $I_{CC}$ | 3.0 | 5.0 | 8.0 | mA | $V_{CC} = 5.0\text{ V}$ |
| 输出电压（空气 / 干土） | $V_{dry}$ | 2.8 | 3.0 | 4.2 | V | 空气基准（$V_{CC}=5.0\text{V}$） |
| 输出电压（饱和水） | $V_{wet}$ | 1.0 | 1.2 | 1.5 | V | 完全浸入水中 |
| 振荡频率 | $f_{osc}$ | 1.0 | 1.5 | 2.0 | MHz | 板载 555 定时器电路 |
| 工作温度 | $T_{opr}$ | -10 | — | 50 | °C | 无凝露 |

## 工作原理与校准

1. **反向电压关系：** 与电阻式传感器不同，**湿度越高，输出电压越低**。在空气中（0% 湿度）输出最高（3.3V 供电时 $\approx 3.0\text{ V}$）；在纯水中（100% 饱和）输出最低（$\approx 1.2\text{ V}$）。
2. **两点校准：** 校准需要为每个传感器记录两个 ADC 值：
   - $ADC_{air}$：传感器置于自由空气中（0% 湿度基准）。
   - $ADC_{water}$：传感器浸入水杯中直至白线位置（100% 湿度基准）。

$$ \text{Moisture \%} = \frac{ADC_{air} - ADC_{raw}}{ADC_{air} - ADC_{water}} \times 100\% $$

## 接线

| 传感器引脚 | → | Arduino（5V 逻辑） | ESP32（3.3V ADC） | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V（或 3.3V） | 3.3V | 供电电压需与 MCU 的 ADC 基准电压匹配 |
| `GND` | | GND | GND | 系统地 |
| `AOUT` | | 模拟引脚 A0 | VP / GPIO36（ADC1） | 模拟输入引脚 |

> [!WARNING]
> 防水注意事项：
> - 只能将传感器插入土壤至 PCB 探头上标出的白色警示线处。
> - 顶部电子部分（包含 555 定时器 IC、电阻和排针连接器）**不防水**。顶部元件接触雨水或灌溉水会导致电路短路。户外部署时，请在顶部 PCB 边缘套上热缩管或涂覆三防漆 / 热熔胶。

## 示例

```cpp
const int sensorPin = A0;

// Replace these values with your 2-point calibration readings
const int AirValue = 620;   // ADC reading in dry air (3.3V reference)
const int WaterValue = 310; // ADC reading in water cup

void setup() {
  Serial.begin(9600);
}

void loop() {
  int rawADC = analogRead(sensorPin);
  
  // Constrain ADC reading within calibrated bounds
  int constrainedADC = constrain(rawADC, WaterValue, AirValue);
  
  // Map inverse voltage to 0-100% moisture percentage
  int moisturePercent = map(constrainedADC, AirValue, WaterValue, 0, 100);

  Serial.print("Raw ADC: ");
  Serial.print(rawADC);
  Serial.print(" | Moisture: ");
  Serial.print(moisturePercent);
  Serial.println("%");

  delay(2000);
}
```

## 常见错误

- **误以为 0 V 是干燥、5 V 是湿润：** 反直觉地解释极性会导致读数颠倒（在干燥土壤中报告 100% 湿度）。
- **用 5 V 供电却用 3.3 V ADC（ESP32 / STM32）读取：** 给 $V_{CC}$ 供 5 V 会使 $V_{dry}$ 输出高达约 4.2 V，超过 ESP32 GPIO 引脚 3.3 V 的最大输入限制。使用 3.3 V 微控制器时务必用 3.3 V 供电。
- **浸没顶部电子部分：** 水接触 555 定时器 IC 和贴片元件会改变振荡频率或导致腐蚀。
- **克隆版电阻错误：** 一些廉价的 v1.2 克隆版使用了错误的稳压器，或输出缓冲线上缺少零欧姆电阻。如果输出电压不随湿度变化，请检查连接器附近的 R4/R5 贴片元件。

## 注意事项

- **v1.2 与 v2.0：** 2.0 版本增加了反接保护二极管和 3.3V 稳压器（如 XC6206），即使供电电压在 3.3 V 至 5 V 之间波动也能保证读数稳定。
