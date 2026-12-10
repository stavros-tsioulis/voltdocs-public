## 概述

**SEN0244**（DFRobot Gravity 模拟 TDS 传感器 / 测量仪）是一款模拟水质传感器，面向水培、水族箱监测、泳池水化学和饮用水检测。它测量**总溶解固体（TDS）**——溶解无机盐（钙、镁、钾、钠）与有机物的总浓度，以 **百万分之一（PPM）** 或毫克每升（mg/L）表示。

SEN0244 围绕交流激励信号发生器电路构建（该电路可防止电化学探头极化并延长探头寿命），通过 3-pin DFRobot Gravity 连接器输出连续的**模拟电压（$0\text{V} \dots 2.3\text{V}$）**。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.5 V DC（标称 3.3 V 或 5.0 V） |
| **输出电压（`A`）** | $0.0\text{V}$ 至 $2.3\text{V}$ 模拟直流电压 |
| **测量范围** | $0\text{ to }1000\text{ PPM}$（$mg/L$） |
| **测量精度** | $\pm 10\%\ \text{F.S.}$（在 $25^\circ\text{C}$ 时） |
| **探头激励** | 交流方波信号（抗极化） |
| **防水探头** | 2 针黑色可浸没 IP68 探头（$60\text{ cm}$ 线缆） |
| **工作电流** | $3.0\text{ mA} \dots 6.0\text{ mA}$ |

## 引脚定义

```pinout module
```

转接板 3-pin 0.1"（2.54 mm）DFRobot Gravity 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 (`A`) | `SIGNAL` | 模拟输出 | $0\text{V} \dots 2.3\text{V}$ 模拟电压输出 |
| 2 (`+`) | `VCC` | 电源 | 供电输入（+3.3 V 至 +5.5 V DC） |
| 3 (`-`) | `GND` | 电源 | 地参考（0 V） |
| 2-Pin 端子 | `PROBE` | 模拟输入 | 用于防水 TDS 探头的 2-pin JST 连接器 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | DC |
| 工作电源电流 | $I_{CC}$ | 3.0 | 4.5 | 6.0 | mA | 主动测量 |
| 输出电压范围 | $V_{out}$ | 0.0 | — | 2.3 | V | $0 \dots 1000\text{ PPM}$ 范围 |
| TDS 测量范围| $TDS$ | 0 | — | 1000 | PPM | 百万分之一（mg/L） |
| TDS 满量程精度| $Acc_{TDS}$| -10.0 | $\pm 10.0$ | +10.0 | % F.S. | $T_{water} = 25^\circ\text{C}$ |
| 探头线缆长度 | $Len$ | — | 60 | — | cm | 可浸没探头线缆 |

## 温度补偿与 TDS 计算

TDS 电导率与温度高度相关（每摄氏度升高 $+2\%/^\circ\text{C}$）。

1. **计算温度补偿系数（$TCF$）：**

$$ TCF = 1.0 + 0.02 \times (T_{water} - 25.0) $$

2. **计算补偿后电压（$V_{comp}$）：**

$$ V_{comp} = \frac{V_{raw}}{TCF} $$

3. **计算 TDS 值（PPM）：**

$$ \text{TDS (PPM)} = \left( 133.42 \cdot V_{comp}^3 - 255.86 \cdot V_{comp}^2 + 857.39 \cdot V_{comp} \right) \times 0.5 $$

## 接线

| SEN0244 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` (`+`) | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` (`-`) | | GND | GND | 系统地 |
| `A` (`SIGNAL`)| | 模拟引脚 A0 | VP / GPIO36 | 模拟电压输出 |

## 示例（带温度补偿的 Arduino 代码）

```cpp
#define TdsSensorPin A0
#define VREF 5.0      // 模拟参考电压（5.0V 或 3.3V）
#define SCOUNT  30    // 中值滤波的采样总数

int analogBuffer[SCOUNT];
int analogBufferTemp[SCOUNT];
int analogBufferIndex = 0, copyIndex = 0;
float averageVoltage = 0, tdsValue = 0, temperature = 25.0; // 水温 25°C

void setup() {
  Serial.begin(115200);
  pinMode(TdsSensorPin, INPUT);
}

void loop() {
  static unsigned long sampleTimepoint = millis();
  if (millis() - sampleTimepoint > 40U) {
    sampleTimepoint = millis();
    analogBuffer[analogBufferIndex] = analogRead(TdsSensorPin);
    analogBufferIndex++;
    if (analogBufferIndex == SCOUNT) analogBufferIndex = 0;
  }

  static unsigned long printTimepoint = millis();
  if (millis() - printTimepoint > 800U) {
    printTimepoint = millis();
    for (copyIndex = 0; copyIndex < SCOUNT; copyIndex++) {
      analogBufferTemp[copyIndex] = analogBuffer[copyIndex];
    }
    averageVoltage = getMedianNum(analogBufferTemp, SCOUNT) * (float)VREF / 1024.0;
    
    // 温度补偿公式
    float compensationCoefficient = 1.0 + 0.02 * (temperature - 25.0);
    float compensationVoltage = averageVoltage / compensationCoefficient;
    
    // 将电压转换为 TDS 值
    tdsValue = (133.42 * pow(compensationVoltage, 3) - 255.86 * pow(compensationVoltage, 2) + 857.39 * compensationVoltage) * 0.5;

    Serial.print("Voltage: "); Serial.print(averageVoltage, 2); Serial.print(" V | ");
    Serial.print("TDS Value: "); Serial.print(tdsValue, 0); Serial.println(" PPM");
  }
}

int getMedianNum(int bArray[], int iFilterLen) {
  int i, j, bTemp;
  for (j = 0; j < iFilterLen - 1; j++) {
    for (i = 0; i < iFilterLen - j - 1; i++) {
      if (bArray[i] > bArray[i + 1]) {
        bTemp = bArray[i];
        bArray[i] = bArray[i + 1];
        bArray[i + 1] = bTemp;
      }
    }
  }
  return bArray[(iFilterLen - 1) / 2];
}
```

## 常见错误

- **将整个探头连接器浸入水中：** 只有 TDS 探头的黑色针尖部分是 IP68 防水的。2-pin JST 连接器盖和信号转接板 PCB 必须保持干燥。
- **忘记温度补偿：** 在没有温度补偿的情况下读取 $20^\circ\text{C}$ 的水，会使计算出的 PPM 产生 $-10\%$ 误差。

## 备注

- **TDS 与 EC（电导率）：** $1\text{ ms/cm EC} \approx 500\text{ PPM TDS}$（使用标准 0.5 换算系数）。
