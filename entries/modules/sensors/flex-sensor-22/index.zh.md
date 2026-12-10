## 概述

**柔性传感器 2.2"**（由 Spectra Symbol 制造，SparkFun 和 Adafruit 分销）是一种柔性碳基可变电阻条。当传感器被物理弯曲时，印刷在其柔性聚合物基板上的导电碳颗粒相互分离，导致电阻随弯曲角度成比例增大。

未弯曲（平整）时，2.2 英寸传感器的标称基线电阻为 **$10\ \text{k}\Omega$**。将传感器背离印刷油墨面弯曲 $90^\circ$，其电阻会增大到约 **$30\ \text{k}\Omega$ 至 $40\ \text{k}\Omega$**。它被广泛用于 VR 数据手套（手指弯曲追踪）、电子机械人偶控制、机器人关节位置检测和可穿戴动作捕捉。

## 快速参考

| | |
|---|---|
| **长度** | 2.2 英寸（$55.88\text{ mm}$）有效长度 |
| **平整电阻（$R_{flat}$）** | $10.0\ \text{k}\Omega \pm 30\%$ |
| **弯曲电阻（$90^\circ$）** | $30.0\ \text{k}\Omega$ 至 $40.0\ \text{k}\Omega$ |
| **电阻容差** | $\pm 30\%$ |
| **额定功率** | 0.5 瓦连续 |
| **弯折寿命** | $>1,000,000$ 次弯曲 |
| **接口** | 2 端无源可变电阻（需要分压电路） |

## 端子布局与物理结构

```pinout
module
```

```
       ┌──────────────────────────────────────────────┐  [=== Pin 1
       │  Spectra Symbol Flex Sensor 2.2" (Ink Facing) │  [=== Pin 2
       └──────────────────────────────────────────────┘
       <--------------- 55.88 mm Active --------------->
```

- **引脚 1 与引脚 2：** 无极性 2 针焊接焊盘排针（$0.1\text{"} / 2.54\text{ mm}$ 间距）。
- **弯曲方向：** 请**背离**印刷文字/油墨面弯曲（使油墨层位于弯曲外侧被拉伸），以获得最大的电阻变化和最长机械寿命。

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 平整电阻 | $R_{flat}$ | 7.0 | 10.0 | 13.0 | kΩ | 完全未弯曲 / 平整 |
| 90° 弯曲电阻 | $R_{90}$ | 25.0 | 35.0 | 45.0 | kΩ | 背离油墨面弯曲 90 度 |
| 180° 弯曲电阻 | $R_{180}$ | 40.0 | 60.0 | 90.0 | kΩ | 弯曲 180 度 |
| 连续额定功率 | $P_{max}$ | — | 0.5 | 1.0 | W | 热额定值 |
| 连续电流限制| $I_{max}$ | — | — | 1.0 | mA | 建议回路电流 |
| 工作温度 | $T_{opr}$ | -35 | 25 | 80 | °C | 环境 |

## 分压电路计算

要将可变电阻转换为微控制器 ADC 可读取的电压，请将柔性传感器与固定的 **$10\ \text{k}\Omega$ 下拉电阻（$R_F$）** 串联：

$$ V_{OUT} = V_{CC} \times \left( \frac{R_F}{R_{flex} + R_F} \right) $$

- **平整状态（$R_{flex} = 10\ \text{k}\Omega$）：**

$$ V_{OUT} = 5.0\text{V} \times \left( \frac{10\text{k}}{10\text{k} + 10\text{k}} \right) = 2.50\text{V} \quad (ADC \approx 512) $$

- **$90^\circ$ 弯曲状态（$R_{flex} = 30\ \text{k}\Omega$）：**

$$ V_{OUT} = 5.0\text{V} \times \left( \frac{10\text{k}}{30\text{k} + 10\text{k}} \right) = 1.25\text{V} \quad (ADC \approx 256) $$

## 接线

| 柔性传感器端子 | → | 连接 | 备注 |
|---|---|---|---|
| 引脚 1 | | $V_{CC}$（5V 或 3.3V 电源轨） | 电源轨 |
| 引脚 2 | | 微控制器模拟 ADC 引脚和 $10\ \text{k}\Omega$ 电阻 | 分压节点 |
| $10\ \text{k}\Omega$ 电阻另一端 | | `GND` | 接地参考 |

> [!WARNING]
> 机械应力释放：
> - 焊接焊盘底部的引脚很脆弱。直接在焊接引脚连接处弯曲传感器会折断导电走线。**务必在引脚根部套上热缩管或涂抹热熔胶** 以释放应力，并将有效柔性部分安装在柔性基材（如手套手指）上。

## 示例

```cpp
const int flexPin = A0;
const float VCC = 5.0;      // ADC Reference Voltage
const float R_DIV = 10000.0; // Fixed 10k resistor

void setup() {
  Serial.begin(9600);
}

void loop() {
  int flexADC = analogRead(flexPin);
  float flexV = flexADC * (VCC / 1023.0);
  
  // Calculate Flex Sensor Resistance
  float R_flex = R_DIV * (VCC / flexV - 1.0);

  // Map estimated angle (10k = 0 deg, 30k = 90 deg)
  float angle = map(R_flex, 10000, 30000, 0, 90);
  angle = constrain(angle, 0, 90);

  Serial.print("ADC: "); Serial.print(flexADC);
  Serial.print(" | Resistance: "); Serial.print(R_flex / 1000.0); Serial.print(" kOhm");
  Serial.print(" | Angle: "); Serial.print(angle); Serial.println(" deg");

  delay(200);
}
```

## 常见错误

- **在底部连接器附近弯曲：** 将机械应力集中在焊接焊盘处会折断内部金属触点。请将弯曲保持在中间 2 英寸的柔性区域内。
- **忘记逐传感器校准：** 不同生产批次的电阻值有 $\pm 30\%$ 的差异（$R_{flat}$ 可能在 $7\ \text{k}\Omega$ 至 $13\ \text{k}\Omega$ 之间）。请始终在代码中用 `map()` 校准平整和弯曲状态的 ADC 阈值。

## 注意事项

- **柔性传感器长度：** 提供 2.2 英寸（短）和 4.5 英寸（长）两种规格。
