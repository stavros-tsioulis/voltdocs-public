## 概述

**TEMT6000** 是 Vishay Semiconductors 制造的模拟硅 NPN 外延平面光电晶体管。它安装在紧凑的 3 引脚扩展板模块上，检测环境光强度并输出与照度成比例的模拟电压。

TEMT6000 专门针对人眼光谱灵敏度曲线设计（明视觉响应峰值在 **$570\text{ nm}$**），可抑制红外（IR）波长，是显示背光控制、日光采集和汽车自动头灯触发中有毒硫化镉（CdS）光敏电阻（LDR）的环保、符合 RoHS 的替代品。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC |
| **输出信号** | 线性模拟电压（0 V 至 $V_{CC}$） |
| **峰值光谱响应** | 570 nm（人眼明视觉曲线） |
| **半灵敏度角** | $\pm 60^\circ$ |
| **集电极电流（$I_{CA}$）** | 100 Lux 时 $50\ \mu\text{A}$（$V_{CE} = 5.0\text{V}$） |
| **暗电流（$I_{CEO}$）** | 典型 $2\text{ nA}$（$0\text{ Lux}$） |
| **板载负载电阻** | 扩展板模块上的 $10\text{ k}\Omega$ 下拉电阻 |

## 引脚图

```pinout
module
```

标准 3 引脚 0.1"（2.54 mm）排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` / `V` | 电源 | 电源电压（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` / `G` | 电源 | 地（0 V） |
| 3 | `OUT` / `S` | 模拟输出 | 与环境光成比例的模拟电压输出 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | DC |
| 集电极光电流 | $I_{CA}$ | 20 | 50 | 100 | µA | $E_v = 100\text{ Lux}$, $V_{CE} = 5.0\text{V}$ |
| 暗电流 | $I_{CEO}$ | — | 2 | 50 | nA | $E_v = 0\text{ Lux}$, $V_{CE} = 5.0\text{V}$ |
| 峰值灵敏度波长| $\lambda_p$| — | 570 | — | nm | 人眼灵敏度曲线 |
| 光谱带宽范围 | $\lambda_{0.5}$ | 440 | — | 800 | nm | 半灵敏度范围 |
| 上升 / 下降时间 | $t_r / t_f$ | — | 15 / 15 | — | µs | $R_L = 1\text{ k}\Omega, I_C = 1\text{ mA}$ |

## 电路原理与 Lux 近似

在标准扩展板上，TEMT6000 光电晶体管集电极接 `VCC`，发射极通过 **$10\text{ k}\Omega$ 下拉电阻**（$R_L$）接 `GND`。`OUT` 电压在 $R_L$ 上测得：

$$ V_{OUT} = I_{CA} \times R_L = I_{CA} \times 10,000\ \Omega $$

在 $100\text{ Lux}$ 时，$I_{CA} \approx 50\ \mu\text{A} \implies V_{OUT} \approx 50\ \mu\text{A} \times 10\text{ k}\Omega = 0.5\text{V}$。

近似 Lux 计算公式：

$$ \text{Illuminance (Lux)} = \frac{V_{OUT}}{V_{CC}} \times 1000 \quad \text{(or } \text{Lux} = \frac{ADC_{raw}}{ADC_{max}} \times 1000 \text{)} $$

## 接线

| TEMT6000 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源电压应与 ADC 参考电压匹配 |
| `GND` | | GND | GND | 系统地 |
| `OUT` | | 模拟引脚 A0 | VP / GPIO36（ADC1） | 线性模拟输出 |

## 示例

```cpp
const int lightSensorPin = A0;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int rawADC = analogRead(lightSensorPin);
  float voltage = (rawADC / 1023.0) * 5.0;
  
  // 近似 Lux 计算
  float lux = (voltage / 5.0) * 1000.0;

  Serial.print("Raw ADC: "); Serial.print(rawADC);
  Serial.print(" | Voltage: "); Serial.print(voltage); Serial.print(" V");
  Serial.print(" | Lux: "); Serial.println(lux);

  delay(500);
}
```

## 常见错误

- **把光电晶体管行为与 CdS 光敏电阻混淆：** CdS 光敏电阻随光照增强而电阻减小（需要分压电路）；TEMT6000 模块直接输出**随光照线性增大**的正电压。
- **期望达到精密照度计的精度：** TEMT6000 可提供出色的相对照度检测，但元件容差（$I_{CA}$ 为 $\pm 50\%$）意味着未校准的 Lux 值只是近似值。

## 注释

- **TEMT6000 与 LDR（CdS）：** 由于含镉，CdS 光敏电阻在许多国家被 RoHS 环保法规禁止；TEMT6000 符合 RoHS 并带红外滤光。
