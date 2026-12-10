## 概述

**MyoWare 肌肉传感器**（AT-04-001）是由 Advancer Technologies 制造、SparkFun 销售的一体化表面肌电（sEMG）生物信号传感器。它专为可穿戴电子、假肢和人机接口设计，可测量肌纤维收缩产生的电位。

MyoWare 模块通过标准生物医学按扣电极直接贴合皮肤。内部运放仪表电路放大微伏级肌肉信号（$100\ \mu\text{V}$ 至 $90\ \text{ mV}$），通过带通滤波去除运动伪影和市电 $50\text{ Hz}/60\text{ Hz}$ 噪声，并进行全波整流与积分。它提供两个输出通道：适合微控制器 ADC 读取的**模拟包络信号（`SIG`）**，以及用于音频处理和频谱分析的**原始交流 EMG 输出（`RAW`）**。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.9 V 至 5.7 V DC（标称 3.3 V 或 5.0 V） |
| **输出信号 1（`SIG`）** | 整流并积分后的模拟包络（$0\text{V}$ 至 $V_{CC}$） |
| **输出信号 2（`RAW`）** | 未整流的原始交流 EMG 波形（以 $\frac{V_{CC}}{2}$ 为中心） |
| **电极** | 3 个按扣连接器（2 个参考/肌肉中部 + 1 个参考线缆） |
| **增益控制** | 板载增益调节微调电位器 |
| **反接保护**| 集成电源保护二极管 |
| **电源电流** | 典型 $9.0\text{ mA}$ |

## 引脚图

```pinout
module
```

扩展板排针引脚与电极按扣连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `+` / `VCC` | 电源 | 电源电压（+2.9 V 至 +5.7 V DC） |
| 2 | `-` / `GND` | 电源 | 地参考（0 V） |
| 3 | `SIG` / `OUT` | 模拟输出 | 整流并平滑后的肌肉包络电压（$0\text{V}$ 至 $V_{CC}$） |
| 4 | `RAW` | 模拟输出 | 以 $V_{CC}/2$ 为中心的原始交流 EMG 信号 |
| 5 | `SHLD` | 电源 | 参考线缆屏蔽层连接 |
| Snap 1 | `MID` | 输入 | 肌肉主体电极按扣 |
| Snap 2 | `END` | 输入 | 肌肉止点电极按扣 |
| Snap 3 | `REF` | 输入 | 参考电极按扣（置于肘部等骨骼、非肌肉区域） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.9 | 3.3 / 5.0 | 5.7 | V | 单电源 |
| 电源电流 | $I_{CC}$ | — | 9.0 | 14.0 | mA | 活动工作 |
| 输入阻抗 | $Z_{in}$ | — | $10^{12}$ | — | Ω | 高阻抗仪表放大器 |
| CMRR | $CMRR$ | 80 | 110 | — | dB | 共模抑制 |
| 带通频率滤波 | $f_{BP}$ | 10 | — | 500 | Hz | 滤除直流漂移与高频 |
| 包络输出电压范围| $V_{sig}$ | 0.0 | — | $V_{CC}$ | V | 与收缩力成比例 |

## 电极放置规则

适当的皮肤准备和电极放置对清晰的 EMG 读数至关重要：

1. **清洁皮肤：** 用酒精棉片清洁目标皮肤区域，去除皮肤油脂和死皮细胞。
2. **肌肉电极（`MID` 与 `END`）：** 将两个一次性凝胶电极扣到 MyoWare 板上。将 `MID` 置于目标肌肉最厚处（肌腹，如肱二头肌或前臂屈肌），并与肌纤维方向平行。
3. **参考电极（`REF`）：** 将参考电极引线放在附近**骨骼/非肌肉区域**（如肘骨、腕关节或膝盖骨）。

```
   [ Muscle Belly ] -----> (Snap MID) ─── (Snap END) [ Muscle Insertion ]
   [ Nearby Bone  ] -----> (Snap REF Reference)
```

## 接线

| MyoWare 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `+` (`VCC`) | | 5V / 3.3V | 3.3V | 供电电压应与 ADC 参考匹配 |
| `-` (`GND`) | | GND | GND | 系统地 |
| `SIG` | | 模拟引脚 A0 | VP / GPIO36 (ADC1) | 包络电压输出 |
| `RAW` | | 模拟引脚 A1 | VN / GPIO39 (ADC1) | 可选的原始交流信号 |

> [!WARNING]
> 为保障市电安全建议使用电池供电：
> - 将表面 EMG 传感器直接连接到人体皮肤时，**务必使用电池为微控制器和传感器供电**（或使用光隔离 USB 端口），以将使用者与市电交流电击危险隔离。

## 示例

```cpp
const int emgPin = A0;
const int ledPin = 13;
const int threshold = 350; // 收缩阈值（0-1023）

void setup() {
  Serial.begin(115200);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int sensorValue = analogRead(emgPin);
  float voltage = (sensorValue / 1023.0) * 5.0;

  Serial.print("EMG Envelope Raw: "); Serial.print(sensorValue);
  Serial.print(" | Voltage: "); Serial.print(voltage); Serial.println(" V");

  // 当肌肉收缩超过阈值时点亮 LED
  if (sensorValue > threshold) {
    digitalWrite(ledPin, HIGH);
  } else {
    digitalWrite(ledPin, LOW);
  }

  delay(50);
}
```

## 常见错误

- **将 `REF` 放在活动肌肉上：** 将参考电极放在收缩的肌肉上会引入共模噪声，抵消 EMG 信号。请始终将 `REF` 贴在骨骼区域。
- **电极片干燥：** 使用干燥或过期的凝胶按扣电极会增加接触电阻，导致 50 Hz/60 Hz 交流嗡鸣噪声。请使用新鲜的导电 ECG/EMG 凝胶电极。

## 备注

- **MyoWare 1.0 与 MyoWare 2.0 对比：** MyoWare 2.0 使用模块化按扣扩展板，提供电源、LED 条形图和蓝牙无线遥测功能。
