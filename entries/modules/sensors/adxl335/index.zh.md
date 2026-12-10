## 概述

**ADXL335** 是 Analog Devices 制造的经典三轴模拟 MEMS 加速度计。它采用紧凑的 $4 \times 4\text{ mm}$ 16 引脚 LFCSP 封装，可在 **$\pm 3g$** 满量程范围内测量动态加速度（运动、振动、冲击）和静态加速度（重力倾斜）。

与输出 $I^2C$ 或 SPI 寄存器的数字加速度计（如 ADXL345 或 MPU6050）不同，ADXL335 为 X、Y、Z 三轴提供纯**比例式模拟电压输出**。每个轴的输出电压以 $\frac{V_{CC}}{2}$（3.3V 供电时为 $1.65\text{V}$）为中心，并以 $300\text{ mV/g}$ 变化。它广泛用于简单的倾斜开关、航模调平以及模拟微控制器项目。

## 快速参考

| | |
|---|---|
| **模块供电电压（`VCC`）** | 3.3 V 至 5.0 V DC（GY-61 模块内含 3.3V 稳压器） |
| **IC 供电电压（`VDD`）** | 1.8 V 至 3.6 V DC（标称 3.3 V） |
| **输出信号** | 3 路比例式模拟电压（$V_X, V_Y, V_Z$） |
| **满量程范围** | $\pm 3g$（典型） |
| **灵敏度** | $300\text{ mV/g}$（3.3V 供电时） |
| **零 $g$ 偏置电压** | $\frac{V_{CC}}{2}$（3.3V 供电时为 $1.65\text{V}$） |
| **工作电流** | 典型 $350\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

常见的 5 引脚 GY-61 转接板排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电电压（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `X` / `XOUT` | 模拟输出 | X 轴加速度模拟电压 |
| 4 | `Y` / `YOUT` | 模拟输出 | Y 轴加速度模拟电压 |
| 5 | `Z` / `ZOUT` | 模拟输出 | Z 轴加速度模拟电压 |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 3.3V 稳压器的电源轨 |
| 工作电源电流 | $I_{CC}$ | — | 350 | 450 | µA | $V_{DD} = 3.0\text{ V}$ |
| 满量程范围 | $Range$ | $\pm 3.0$ | $\pm 3.6$ | — | g | 最小量程 $\pm 3.0g$ |
| 灵敏度 | $S_{acc}$ | 270 | 300 | 330 | mV/g | 与 $V_{DD} = 3.3\text{V}$ 成比例 |
| 零 $g$ 电压输出 | $V_{0g}$ | 1.5 | 1.65 | 1.8 | V | $V_{DD} = 3.3\text{ V}$ |
| 带宽（X、Y） | $f_{XY}$ | 0.5 | 500 | 1600 | Hz | 由外部滤波电容 $C_X, C_Y$ 设定 |
| 带宽（Z） | $f_Z$ | 0.5 | 500 | 550 | Hz | 由外部滤波电容 $C_Z$ 设定 |

## 模拟电压换算公式

由于输出是**比例式**的（与供电电压 $V_{DD}$ 成正比），以 $g$ 为单位的加速度按下式计算：

$$ \text{Acceleration } (g) = \frac{V_{out} - V_{zero\_g}}{\text{Sensitivity}} = \frac{V_{out} - (V_{DD} / 2)}{0.300\text{ V/g}} $$

对于 Arduino 上的 10 位 ADC 读数（3.3V 参考 $V_{REF} = 3.3\text{V}$）：

$$ g_x = \frac{\left( ADC_x - 512 \right) \times 3.3}{1023 \times 0.300} $$

## 接线

| ADXL335 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 3.3V | 3.3V | 将 3.3V 引脚接到 Arduino 的 `AREF` 引脚 |
| `GND` | | GND | GND | 系统地 |
| `X`   | | Analog A0 | VP / GPIO36 (ADC1) | X 轴模拟信号 |
| `Y`   | | Analog A1 | VN / GPIO39 (ADC1) | Y 轴模拟信号 |
| `Z`   | | Analog A2 | GPIO34 (ADC1) | Z 轴模拟信号 |

> [!WARNING]
> ADC 参考电压匹配：
> - 由于 ADXL335 的输出灵敏度随供电电压变化（3.3V 时为 $300\text{ mV/g}$，5V 时为 $450\text{ mV/g}$），微控制器的 ADC 参考电压（$V_{REF}$）**必须**与 ADXL335 的供电电压一致。
> - 在 5V Arduino 开发板上，请把 Arduino 的 3.3V 引脚接到 `AREF` 引脚，并在软件中调用 `analogReference(EXTERNAL)`。

## 示例

```cpp
const int xPin = A0;
const int yPin = A1;
const int zPin = A2;

// 零 g ADC 基线（每个传感器单独校准）
int zeroG_X = 512;
int zeroG_Y = 512;
int zeroG_Z = 512;

void setup() {
  Serial.begin(9600);
  // 在 5V Arduino Uno 上把 ADC 参考设为 3.3V 的 AREF 引脚
  analogReference(EXTERNAL);
}

void loop() {
  int rawX = analogRead(xPin);
  int rawY = analogRead(yPin);
  int rawZ = analogRead(zPin);

  // 3.3V / 1024 = 每计数 3.22 mV；300 mV/g 灵敏度 -> 每计数 0.0107 g
  float gx = (rawX - zeroG_X) * 0.0107;
  float gy = (rawY - zeroG_Y) * 0.0107;
  float gz = (rawZ - zeroG_Z) * 0.0107;

  Serial.print("X: "); Serial.print(gx); Serial.print(" g\t");
  Serial.print("Y: "); Serial.print(gy); Serial.print(" g\t");
  Serial.print("Z: "); Serial.print(gz); Serial.println(" g");

  delay(200);
}
```

## 常见错误

- **在 5V Arduino 上未设置 `analogReference(EXTERNAL)`：** 用默认 5.0V ADC 参考去读取 3.3V 模拟传感器会降低测量分辨率并使 $g$ 值计算失真。
- **忘记做逐传感器零 $g$ 偏置校准：** 制造公差会带来 $\pm 150\text{ mV}$ 的偏置漂移。请把传感器平放在水平面上，校准 X、Y 的零 $g$ ADC 常数以及 Z 的 $+1g$ 常数。

## 备注

- **ADXL335 与 ADXL345 对比：** ADXL335 是三轴模拟输出（最大 $\pm 3g$）；ADXL345 是 13 位数字 $I^2C$/SPI 输出（最大 $\pm 16g$）。
