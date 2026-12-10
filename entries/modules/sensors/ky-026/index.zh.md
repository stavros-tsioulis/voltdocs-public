## 概述

**KY-026** 是 Keyes 37 合 1 传感器套件系列中的红外（IR）火焰探测传感器模块。它专为探测明火、打火机火焰和燃烧源而设计，采用调谐到 **$760\text{ nm}$ 至 $1100\text{ nm}$** 红外光波长（明火的主要红外发射光谱）的高速黑色环氧封装 NPN 光电晶体管。

该模块将红外光电二极管与 LM393 差分电压比较器和多圈灵敏度电位器配合使用。它提供两路输出通道：用于估计距离/强度的连续 **模拟电压输出（`AO`）**，以及当红外强度超过电位器设定阈值时拉低的 **数字阈值输出（`DO`）**。它被广泛用于消防迷你相扑机器人、炉灶安全报警和火焰监测。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.5 V DC |
| **光谱灵敏度** | $760\text{ nm}$ 至 $1100\text{ nm}$（峰值灵敏度在 $940\text{ nm}$） |
| **探测角度** | $60^\circ$ 定向锥角 |
| **探测距离** | 最远 $80\text{ cm}$ 至 $100\text{ cm}$（针对标准打火机火焰） |
| **输出** | 模拟电压（`AO`）和数字 LM393 比较器（`DO`）双路输出 |
| **板载指示** | 电源 LED（红色）+ 数字报警输出 LED（绿色） |
| **工作电流** | 典型 $15\text{ mA}$ |

## 引脚分布

```pinout
module
```

标准 4 针 0.1"（2.54 mm）转接模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `AO` | 模拟输出 | 模拟电压输出（火焰红外强度越高，电压越低） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `VCC` / `+` | 电源 | 供电输入（+3.3 V 至 +5.5 V DC） |
| 4 | `DO` | 数字输出 | LM393 比较器数字输出（检测到火焰时为低电平） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | DC |
| 峰值波长 | $\lambda_{peak}$ | — | 940 | — | nm | 火焰红外光谱 |
| 光谱带宽 | $\lambda_{range}$| 760 | — | 1100 | nm | 响应范围 |
| 探测角度 | $\theta$ | — | 60 | — | deg | 半灵敏度角 |
| 打火机火焰距离 | $Dist_{flame}$| 10 | 50 | 100 | cm | 暗室中的标准打火机火焰 |
| 响应时间 | $t_{res}$ | — | 15 | — | µs | 光电晶体管响应时间 |

## 工作原理与信号行为

- **无火焰 / 黑暗：** 光电二极管电导率接近零（$R_{dark} > 1\ \text{M}\Omega$）。模拟输出 `AO` 接近 $V_{CC}$（$\sim 5\text{V}$），`DO` 为高电平（$V_{CC}$）。
- **有火焰：** 火焰的红外辐射使光电二极管电导率增大，通过板载下拉电阻抽取电流。模拟电压 `AO` **向 0V 下降**。当 `AO` 低于微调电位器设定的阈值时，`DO` 切换为 **低电平（0V）**，绿色 LED 点亮。

$$ V_{AO} \propto \frac{1}{\text{Flame IR Intensity}} $$

## 接线

| KY-026 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC`（`+`） | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `AO`  | | 模拟引脚 A0 | VP / GPIO36（ADC1） | 模拟火焰强度信号 |
| `DO`  | | 数字引脚 D2 | GPIO 4 | 数字阈值触发 |

> [!WARNING]
> 阳光和白炽灯误触发：
> - 直射阳光、卤素灯和白炽灯泡会发出大量 $760\text{--}1100\text{ nm}$ 红外辐射，导致 KY-026 误报。请使传感器避开直射阳光，或在环境室内光照下校准电位器阈值。

## 示例

```cpp
const int flameAnalogPin = A0;
const int flameDigitalPin = 2;
const int buzzerPin = 13;

void setup() {
  Serial.begin(9600);
  pinMode(flameDigitalPin, INPUT);
  pinMode(buzzerPin, OUTPUT);
}

void loop() {
  int rawAnalog = analogRead(flameAnalogPin);
  int digitalVal = digitalRead(flameDigitalPin);

  float voltage = (rawAnalog / 1023.0) * 5.0;

  Serial.print("Analog AO: "); Serial.print(rawAnalog);
  Serial.print(" ("); Serial.print(voltage); Serial.print(" V)\t| Digital DO: ");

  if (digitalVal == LOW) {
    Serial.println("FLAME DETECTED! ALARM ON!");
    digitalWrite(buzzerPin, HIGH);
  } else {
    Serial.println("Safe (No Flame)");
    digitalWrite(buzzerPin, LOW);
  }

  delay(200);
}
```

## 常见错误

- **模拟逻辑颠倒：** 请记住 **模拟电压越低表示火焰强度越高**。接近 0V 的读数表示光电二极管正前方有强烈火焰。
- **熔化光电二极管透镜：** 黑色环氧光电二极管透镜是塑料材质。请勿将明火打火机靠近到 $10\text{ cm}$ 以内，以免熔化透镜。

## 注意事项

- **KY-026 与 MQ-2 对比：** KY-026 通过光学方式即时探测红外火焰辐射（响应时间 $15\ \mu\text{s}$）；MQ-2 通过化学反应检测可燃气体浓度（LPG、烟雾、丙烷）。
