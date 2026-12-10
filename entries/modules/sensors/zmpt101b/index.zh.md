## 概述

**ZMPT101B** 模块是一款有源单相交流电压测量传感器，可将高压市电交流（$100\text{V}$ 至 $250\text{V}$ RMS）安全降压为适合微控制器 ADC 输入的低压模拟正弦波。

该模块采用精密微型电流型电压互感器（ZMPT101B，1:1 变比），可在市电电网与低压逻辑电路之间提供高达 **$4000\text{V}$ AC** 的电气隔离。板载 LM358 运放电路提供 $\frac{V_{CC}}{2}$ 直流偏置（5V 供电时为 $2.5\text{V}$）和放大电位器调节，使微控制器能够采样真实的交流波形并计算 RMS 电压。

## 快速参考

| | |
|---|---|
| **模块供电电压（`VCC`）** | 标称 5.0 V DC（4.5 V 至 5.5 V） |
| **交流输入电压范围** | 0 V 至 250 V AC RMS（50 Hz / 60 Hz） |
| **电气隔离额定值** | 4000 V AC |
| **输出信号** | 以 $\frac{V_{CC}}{2}$（$2.5\text{V}$）为中心的模拟交流正弦波 |
| **互感器变比** | 1000 : 1000（额定初级/次级电流 $2\text{ mA}$） |
| **板载调节** | 用于输出增益校准的多圈微调电位器 |

## 端子

```pinout
module
```

### 高压市电端子（2-pin 螺钉端子）

| 引脚 | 信号 | 说明 |
|---|---|---|
| `L` | 交流火线 | 连接市电火线（$100\text{V}$ 至 $250\text{V}$ AC） |
| `N` | 交流零线 | 连接市电零线 |

### 低压控制排针（4-pin 0.1" 排针）

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+5.0 V DC） |
| 2 | `OUT` / `OUT1` | 模拟输出 | 以 2.5 V 为中心的模拟交流输出电压 |
| 3 | `NC` / `OUT2` | 未使用 | 重复的地引脚或未连接引脚 |
| 4 | `GND` | 电源 | 系统地（0 V） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 4.5 | 5.0 | 5.5 | V | DC |
| 交流输入电压范围 | $V_{in\_AC}$ | 0 | 230 | 250 | V RMS | 50 Hz / 60 Hz 市电 |
| 额定初级电流 | $I_{pri}$ | — | 2.0 | 2.0 | mA | 经内部限流电阻 |
| 额定次级电流 | $I_{sec}$ | — | 2.0 | 2.0 | mA | 互感器输出 |
| 介质强度 | $V_{iso}$ | 4000 | — | — | V AC | 隔离屏障 |
| 直流偏置电压 | $V_{offset}$ | 2.4 | 2.5 | 2.6 | V | $V_{CC} = 5.0\text{ V}$ |
| 相位误差 | $\phi$ | — | $\le 20$ | — | min | 在 $50\text{ Hz}$（$2\text{ mA}$）时 |
| 工作温度 | $T_{opr}$ | -40 | — | 70 | °C | 环境 |

## 采样与 RMS 计算

`OUT` 引脚输出围绕 $2.5\text{V}$ 振荡的模拟正弦波。要计算真实的均方根（$V_{RMS}$）电压：

1. **高频采样：** 在 1–2 个完整的市电周期内（50 Hz 为 $20\text{ ms}$，60 Hz 为 $16.6\text{ ms}$）对 `OUT` 模拟引脚采样，至少获取 100–200 个 ADC 读数。
2. **减去直流偏置：** 从每个读数中减去直流中点偏置（5V 下 10 位 ADC 的 $ADC_{zero} \approx 512$）：$v[i] = ADC[i] - ADC_{zero}$。
3. **平方并平均：** 计算采样平方的平均值：$V_{mean\_sq} = \frac{1}{N} \sum v[i]^2$。
4. **比例系数：** 将 $\sqrt{V_{mean\_sq}}$ 乘以校准后的增益常数（$K_{cal}$）：

$$ V_{RMS} = K_{cal} \times \sqrt{ \frac{1}{N} \sum_{i=1}^{N} \left( ADC[i] - ADC_{zero} \right)^2 } $$

## 接线

| ZMPT101B 引脚 | → | Arduino（5V ADC） | ESP32（3.3V ADC） | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V | 5V（或 3.3V） | 为 LM358 运放供电 |
| `GND` | | GND | GND | 系统地 |
| `OUT` | | 模拟引脚 A0 | VP / GPIO36 (ADC1) | **在 3.3V ADC 上需使用分压器** |

> [!WARNING]
> 高压安全与 ESP32 ADC 警告：
> - 蓝色螺钉端子排直接连接到 230V 交流市电。请确保有适当的绝缘外壳保护。
> - 5V 供电时，`OUT` 的峰峰值输出电压可在 $0.5\text{V}$ 至 $4.5\text{V}$ 之间摆动。连接到 3.3V ADC（如 ESP32）时，请调低板载微调电位器，使峰值输出电压不超过 $3.3\text{V}$，或使用 3.3V 为模块供电。

## 示例

```cpp
const int sensorPin = A0;
const float calibrationFactor = 0.525; // 根据万用表读数调整

void setup() {
  Serial.begin(9600);
}

void loop() {
  long sumSquare = 0;
  int sampleCount = 0;
  unsigned long startTime = millis();

  // 在 200 ms 内采样（10 个完整的 50 Hz 交流周期）
  while (millis() - startTime < 200) {
    int raw = analogRead(sensorPin);
    int zeroCentered = raw - 512; // 减去 2.5V 直流偏置
    sumSquare += (long)zeroCentered * zeroCentered;
    sampleCount++;
  }

  float meanSquare = (float)sumSquare / sampleCount;
  float rmsADC = sqrt(meanSquare);
  float voltageRMS = rmsADC * calibrationFactor;

  Serial.print("Sampled: "); Serial.print(sampleCount);
  Serial.print(" | AC Voltage: "); Serial.print(voltageRMS); Serial.println(" V RMS");

  delay(1000);
}
```

## 常见错误

- **单次采样 `analogRead()`：** 对交流正弦波只取一次瞬时采样，会得到 0V 至 250V 之间的随机值，具体取决于 ADC 在 50 Hz 周期中的触发位置。务必在完整周期内计算 RMS。
- **忘记校准电位器增益：** 全新的 ZMPT101B 模块出厂时电位器位置未校准。请用万用表测量市电交流电压，并调节蓝色微调电阻，直到代码读数与万用表读数一致。

## 备注

- **ZMPT101B 与电阻分压器：** ZMPT101B 提供 $4000\text{V}$ 磁隔离；直接使用电阻分压器会将市电交流直接连接到微控制器地，造成严重的电击和设备危险。
