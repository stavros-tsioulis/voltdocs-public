## 概述

**KY-024** 是 Keyes 传感器套件系列中的线性磁场传感器模块。与锁存型或数字霍尔开关（如 A3144）不同，KY-024 采用 **49E / SS49E 线性霍尔元件**，输出与磁场强度和极性（南极与北极）成比例的连续模拟电压。

该模块配备板载 LM393 差分电压比较器和多圈微调电位器，提供双输出：
1. **模拟输出（`AO`）：** 反映磁通密度的连续模拟电压（$1.4\text{ to }3.0\text{ mV/Gauss}$）。
2. **数字输出（`DO`）：** 当磁场强度超过电位器设定阈值时切换为低电平（0V）。

它广泛用于测量电机轴转速、检测磁铁接近、感测电流强度和进行非接触位置测量。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.5 V DC（标称 5.0 V） |
| **传感器元件** | 49E 线性霍尔效应传感器 |
| **静态电压（$V_{0G}$）** | $V_{CC} / 2 \approx 2.5\text{V}$（零磁场时） |
| **灵敏度** | $1.4\text{ to }3.0\text{ mV/Gauss}$ |
| **磁极性响应** | 南极使 $V_{AO}$ 高于 $2.5\text{V}$；北极使 $V_{AO}$ 低于 $2.5\text{V}$ |
| **输出** | 双路模拟电压（`AO`）与数字 LM393 比较器（`DO`） |
| **指示灯** | 电源 LED（红）+ 数字报警输出 LED（绿） |

## 引脚图

```pinout
module
```

标准 4 引脚 0.1"（2.54 mm）扩展板模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `AO` | 模拟输出 | 连续模拟电压输出（$0.5\text{V}$ 至 $V_{CC}-0.5\text{V}$） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `VCC` / `+` | 电源 | 电源输入（+3.3 V 至 +5.5 V DC） |
| 4 | `DO` | 数字输出 | LM393 比较器数字输出（超过磁场阈值时为低电平） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | DC |
| 静态输出电压| $V_{0G}$ | 2.25 | 2.50 | 2.75 | V | $B = 0\text{ Gauss}$，$V_{CC} = 5.0\text{V}$ |
| 灵敏度 | $Sens$ | 1.4 | 1.8 | 3.0 | mV/G | $25^\circ\text{C}$ 时测量 |
| 磁场范围 | $B_{range}$ | -1000 | — | +1000 | Gauss | 线性工作范围 |
| 输出灌/拉电流| $I_{out}$ | — | 1.5 | 10 | mA | 模拟输出引脚 |
| 工作电流 | $I_{CC}$ | — | 15 | 20 | mA | 板级工作电流 |

## 模拟输出电压数学

模拟输出电压 $V_{AO}$ 对磁通密度 $B$（高斯）呈线性响应：

$$ V_{AO} = V_{0G} + (Sens \times B) $$

对于典型的 $5.0\text{V}$ 电源（$V_{0G} = 2.50\text{V}$，$Sens = 1.8\text{ mV/Gauss}$）：
- **无磁铁（$B = 0\text{ G}$）：** $V_{AO} = 2.50\text{V} \quad (ADC \approx 512)$
- **南极接近（$B = +500\text{ G}$）：** $V_{AO} = 2.50\text{V} + (0.0018 \times 500) = 3.40\text{V} \quad (ADC \approx 696)$
- **北极接近（$B = -500\text{ G}$）：** $V_{AO} = 2.50\text{V} - (0.0018 \times 500) = 1.60\text{V} \quad (ADC \approx 327)$

## 接线

| KY-024 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC`（`+`） | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `AO`  | | 模拟引脚 A0 | VP / GPIO36 | 模拟磁通电压 |
| `DO`  | | 数字引脚 D2 | GPIO 4 | 数字阈值触发 |

## 示例

```cpp
const int hallAnalogPin = A0;
const int hallDigitalPin = 2;

void setup() {
  Serial.begin(9600);
  pinMode(hallDigitalPin, INPUT);
}

void loop() {
  int rawADC = analogRead(hallAnalogPin);
  int digitalState = digitalRead(hallDigitalPin);

  float voltage = (rawADC / 1023.0) * 5.0;
  // 相对 2.5V 零点估算高斯值（1.8 mV/Gauss）
  float gauss = (voltage - 2.50) / 0.0018;

  Serial.print("Raw ADC: "); Serial.print(rawADC);
  Serial.print(" | Voltage: "); Serial.print(voltage); Serial.print(" V");
  Serial.print(" | Field: "); Serial.print(gauss); Serial.print(" Gauss");
  Serial.print(" | DO: "); Serial.println(digitalState == LOW ? "TRIGGERED" : "NORMAL");

  delay(200);
}
```

## 常见错误

- **期望数字锁存行为：** 与 A3144（锁存数字输出状态）不同，KY-024 的输出是线性的。数字 `DO` 引脚仅在磁铁物理靠近传感器时触发。
- **忽略磁极性方向：** 将磁铁翻转会使电压方向反转（如从 $>2.5\text{V}$ 变为 $<2.5\text{V}$）。若 `DO` 无法触发，请反转磁铁朝向。

## 注释

- **KY-024 与 A3144：** KY-024 使用 49E 线性元件提供连续模拟电压和双输出；A3144 仅提供开集电极数字开关。
