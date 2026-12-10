## 概述

**FSR 402** 是 Interlink Electronics 生产的坚固单区力敏电阻（FSR）。它具有 0.5 英寸（$12.7\text{ mm}$）的圆形有效感应直径，封装在薄的（$0.45\text{ mm}$）聚合物中，其施加的机械力与电阻之间呈非线性反比关系。

未按压时，FSR 402 相当于开路，基线电阻超过 **$1\ \text{M}\Omega$**。施加轻触（$\approx 20\text{ grams} / 0.2\text{ N}$）会突破接触阈值，使电阻急剧下降到 $\sim 100\ \text{k}\Omega$；用力按压（$\approx 2\text{ kg} / 20\text{ N}$）则会使电阻降至 **$1\ \text{k}\Omega$** 以下。它被广泛用于电子鼓垫、触敏乐器、机器人夹爪力反馈和床位占用检测。

## 快速参考

| | |
|---|---|
| **有效感应区域** | 0.5" 直径（$12.7\text{ mm}$）圆盘 |
| **整体尺寸** | $18.28\text{ mm} \times 60.96\text{ mm} \times 0.45\text{ mm}$ |
| **力灵敏度范围** | $0.2\text{ N}$ 至 $20.0\text{ N}$（$20\text{ grams}$ 至 $2000\text{ grams}$） |
| **未按压电阻** | $> 1.0\ \text{M}\Omega$（开路） |
| **满载电阻（20N）**| $< 1.0\ \text{k}\Omega$ |
| **触发力（导通阈值）**| 约 20 克（$0.2\text{ N}$） |
| **开关寿命** | $>10,000,000$ 次动作 |
| **接口** | 2 端无源可变电阻（需要分压电路或运放） |

## 端子布局与机械几何

```pinout
module
```

```
       ┌───────────────────────┐
       │     (O) Active Area   │  [=== Pin 1
       │       Ø 12.7 mm       │  [=== Pin 2
       └───────────────────────┘
```

- **引脚 1 与引脚 2：** 无极性 2 针母头焊接端子连接器（$0.1\text{"} / 2.54\text{ mm}$ 间距）。
- **作用端：** 为获得最大力量传递，应通过放置在圆形有效中心区域上方的软橡胶垫或半球形橡胶凸头（作用端）施力。避免用尖锐金属边缘按压。

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 触发力 | $F_{break}$ | 0.1 | 0.2 | 0.3 | N | 初始接触阈值（约 20 g） |
| 力灵敏度范围| $F_{range}$ | 0.2 | — | 20.0 | N | 连续感应范围 |
| 静态电阻 | $R_{stand}$ | 1.0 | 10.0 | — | MΩ | 未按压 |
| 满载电阻 | $R_{full}$ | 0.5 | 1.0 | 2.0 | kΩ | 施加 20 N（约 2 kg）的力 |
| 重复性 | $Rep$ | -5% | $\pm 2.5\%$| +5%| — | 单个器件重复性 |
| 迟滞 | $Hys$ | — | 10% | — | — | $(R_{increase} - R_{decrease}) / R$ |
| 连续额定功率| $P_{max}$ | — | 0.5 | — | W | 最大连续热功率 |

## 分压电路计算

要在模拟微控制器 ADC 上读取力值，请将 FSR 402 与固定的 **$10\ \text{k}\Omega$ 下拉电阻（$R_M$）** 串联：

$$ V_{OUT} = V_{CC} \times \left( \frac{R_M}{R_{FSR} + R_M} \right) $$

- **未按压状态（$R_{FSR} > 1\ \text{M}\Omega$）：**

$$ V_{OUT} \approx 5.0\text{V} \times \left( \frac{10\text{k}}{1000\text{k} + 10\text{k}} \right) \approx 0.05\text{V} \quad (ADC \approx 0) $$

- **轻压（$R_{FSR} \approx 30\ \text{k}\Omega$）：**

$$ V_{OUT} = 5.0\text{V} \times \left( \frac{10\text{k}}{30\text{k} + 10\text{k}} \right) = 1.25\text{V} \quad (ADC \approx 256) $$

- **重压（$R_{FSR} \approx 1\ \text{k}\Omega$）：**

$$ V_{OUT} = 5.0\text{V} \times \left( \frac{10\text{k}}{1\text{k} + 10\text{k}} \right) = 4.54\text{V} \quad (ADC \approx 930) $$

## 接线

| FSR 402 引脚 | → | 连接 | 备注 |
|---|---|---|---|
| 引脚 1 | | $V_{CC}$（5V 或 3.3V 电源轨） | 电源轨 |
| 引脚 2 | | 微控制器模拟 ADC 引脚和 $10\ \text{k}\Omega$ 电阻 | 分压节点 |
| $10\ \text{k}\Omega$ 电阻另一端 | | `GND` | 接地参考 |

## 示例

```cpp
const int fsrPin = A0;
const float VCC = 5.0;       // ADC Reference Voltage
const float R_DIV = 10000.0;  // Fixed 10k resistor

void setup() {
  Serial.begin(9600);
}

void loop() {
  int fsrADC = analogRead(fsrPin);
  
  if (fsrADC > 10) { // If pressure detected
    float fsrV = fsrADC * (VCC / 1023.0);
    float fsrR = R_DIV * (VCC / fsrV - 1.0); // Calculate FSR Resistance

    Serial.print("Raw ADC: "); Serial.print(fsrADC);
    Serial.print(" | Voltage: "); Serial.print(fsrV); Serial.print(" V");
    Serial.print(" | Resistance: "); Serial.print(fsrR / 1000.0); Serial.println(" kOhm");
  } else {
    Serial.println("No force applied (Unpressed)");
  }

  delay(200);
}
```

## 常见错误

- **直接在银色柔性焊接端子上焊接：** 直接焊接会熔化柔性聚酯基材。请使用公/母跳线排针或压接连接器。
- **将 FSR 用于精密电子秤：** FSR 402 是定性力/触摸传感器（精度 $\pm 15\%$ 至 $\pm 25\%$），而非精密称重传感器。如需构建精密电子秤，请使用称重传感器配合 HX711 ADC。

## 注意事项

- **FSR 系列：** FSR 400（5mm 微型圆盘）、FSR 402（12.7mm 圆盘）、FSR 406（38mm 方形）、FSR 408（600mm 长条）。
