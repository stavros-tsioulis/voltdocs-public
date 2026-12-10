## 概述

**KY-018** 是 Keyes 37 合 1 传感器套件系列中的经典光敏电阻（Light Dependent Resistor / LDR）模块。它以 5mm 硫化镉（CdS）光电导元件为核心，随着环境光照增加，其内部电阻连续下降。

该模块将 LDR 与板载 **$10\ \text{k}\Omega$ 固定下拉电阻**串联，构成简单的分压电路。它输出随光照增强而升高、在暗环境中降低的连续**模拟电压（`AO`）**，非常适合自动夜灯、太阳能板跟踪器和光照水平监测器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.5 V DC（标称 5.0 V） |
| **传感器类型** | 5mm CdS 光电导 LDR 元件 |
| **暗电阻（$R_{dark}$）** | $> 1.0\ \text{M}\Omega$（完全黑暗时） |
| **光照电阻（$R_{10lux}$）**| $10\ \text{k}\Omega \dots 20\ \text{k}\Omega$（10 Lux 环境光下） |
| **峰值光谱响应** | $540\text{ nm}$（与人眼视觉响应高度吻合） |
| **输出信号** | 模拟电压（$0\text{V} \dots V_{CC}$） |
| **固定电阻** | 板载 $10\ \text{k}\Omega$ 下拉电阻 |

## 引脚图

```pinout
module
```

标准 3 引脚 0.1"（2.54 mm）模块排针：

```
        ┌───────────────────┐
        │  [CdS LDR 传感器] │
        └─┬───────┬───────┬─┘
          S      VCC     GND
          1       2       3
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1（`S`） | `AO` / `SIGNAL` | 模拟输出 | 分压输出引脚（电压高 = 明亮，电压低 = 黑暗） |
| 2（`中间`） | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.5 V DC） |
| 3（`-`） | `GND` | 电源 | 地参考（0 V） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | DC |
| 暗电阻 | $R_{dark}$ | 1.0 | 5.0 | 10.0 | MΩ | 移去光照后 10 秒 |
| 光照电阻（10 Lux）| $R_{10}$ | 10 | 15 | 20 | kΩ | 10 Lux 照度（2854K） |
| 响应时间（上升） | $t_{rise}$| — | 20 | 30 | ms | 暗到亮阶跃 |
| 响应时间（下降） | $t_{fall}$| — | 30 | 40 | ms | 亮到暗阶跃 |
| 光谱峰值 | $\lambda_{peak}$| — | 540 | — | nm | 绿/黄光灵敏度 |

## 分压电路数学

$$ V_{AO} = V_{CC} \times \left( \frac{10\text{k}\Omega}{R_{LDR} + 10\text{k}\Omega} \right) $$

- **明亮房间（$R_{LDR} \approx 2\ \text{k}\Omega$）：**

$$ V_{AO} = 5.0\text{V} \times \left( \frac{10\text{k}}{2\text{k} + 10\text{k}} \right) \approx 4.16\text{V} \quad (ADC \approx 850) $$

- **完全黑暗（$R_{LDR} \approx 2\ \text{M}\Omega$）：**

$$ V_{AO} = 5.0\text{V} \times \left( \frac{10\text{k}}{2000\text{k} + 10\text{k}} \right) \approx 0.02\text{V} \quad (ADC \approx 5) $$

## 接线

| KY-018 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC`（中间） | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND`（`-`） | | GND | GND | 系统地 |
| `S`（`SIGNAL`）| | 模拟引脚 A0 | VP / GPIO36 | 模拟光照电平电压 |

## 示例

```cpp
const int ldrPin = A0;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int rawADC = analogRead(ldrPin);
  float voltage = (rawADC / 1023.0) * 5.0;

  Serial.print("Raw ADC: "); Serial.print(rawADC);
  Serial.print(" | Voltage: "); Serial.print(voltage); Serial.print(" V | Status: ");

  if (rawADC > 700) {
    Serial.println("Bright Daylight");
  } else if (rawADC > 300) {
    Serial.println("Indoor Lighting");
  } else {
    Serial.println("Dark Environment");
  }

  delay(300);
}
```

## 常见错误

- **期望获得校准的 Lux 值：** CdS 光敏电阻批次容差大（$\pm 40\%$）且响应曲线呈非线性对数。它们更适合定性环境光指示，而非精密照度计（校准照度请使用 BH1750 或 TSL2591）。
- **电源与地引脚接反：** 将 `VCC` 接到引脚 3（`-`）会在 LDR 变亮时通过 $10\ \text{k}\Omega$ 电阻短路电源轨。

## 注释

- **KY-018 与 TEMT6000 与 BH1750：** KY-018 使用简单的 CdS 光敏电阻；TEMT6000 使用 NPN 光电晶体管；BH1750 使用校准的数字 $I^2C$ 传感器。
