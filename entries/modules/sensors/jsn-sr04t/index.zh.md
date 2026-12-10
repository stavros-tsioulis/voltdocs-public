## 概述

**JSN-SR04T**（以及更新的 V2.0 / V3.0 / AJ-SR04M 版本）是一款防水超声波测距模块，适用于户外环境监测、水箱液位检测、汽车倒车雷达和工业料仓料位系统。

它由一个密封的 IP68 防水换能器探头（$2.5\text{ meter}$ 线缆）连接到驱动板组成，可测量 **$20\text{ cm}$ 至 $600\text{ cm}$（$6.0\text{ meters}$）** 的距离。JSN-SR04T V2.0/V3.0 的 PCB 背面带有焊接跳线，可在标准 **HC-SR04 触发/回波模式**、自动 UART 模式或低功耗串口模式下工作。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.0 V 至 5.5 V DC（标称 5.0 V） |
| **接口模式** | 模式 0（触发/回波）、模式 1（自动 UART）、模式 2（受控 UART） |
| **测距范围** | $20\text{ cm}$ 至 $600\text{ cm}$（$0.2\text{m} \dots 6.0\text{m}$） |
| **盲区（最小距离）**| 由于单换能器振铃衰减时间，为 $20\text{ cm}$（$8\text{"}$） |
| **超声波频率** | $40\text{ kHz}$ |
| **感应波束角** | $45^\circ \text{ to } 75^\circ$ 宽锥形波束 |
| **换能器探头** | 密封 IP68 防水单元件收发器 |
| **工作电流** | 工作时 $30\text{ mA}$ / 低功耗模式 $<5\ \mu\text{A}$ |

## 引脚分布

```pinout module
```

驱动处理板 4 针排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+3.0 V 至 +5.5 V DC） |
| 2 | `Trig` / `TX`| 数字输入 | 触发脉冲输入（模式 0）/ UART TX 输出（模式 1 和 2） |
| 3 | `Echo` / `RX`| 数字输出 | 回波脉冲输出（模式 0）/ UART RX 输入（模式 2） |
| 4 | `GND` | 电源 | 接地参考（0 V） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 3.0 | 5.0 | 5.5 | V | DC |
| 工作供电电流 | $I_{CC}$ | — | 30 | 50 | mA | 主动 40 kHz 脉冲发射 |
| 最小距离（盲区）| $Dist_{min}$| — | 20 | 25 | cm | 振铃衰减限制 |
| 最大距离 | $Dist_{max}$| 450 | 600 | 650 | cm | 大型平坦硬目标 |
| 波束角 | $\theta$ | 45 | 60 | 75 | ° | 宽声锥 |
| 触发脉冲宽度 | $t_{trig}$ | 10 | 20 | — | µs | `Trig` 引脚上的高电平脉冲 |

## PCB 焊接跳线模式（JSN-SR04T V2.0 / V3.0）

- **模式 0（默认 - 断开跳线 `R27` 和 `M1`）：** **兼容 HC-SR04 模式。** 向 `Trig` 发送 $10\ \mu\text{s}$ 高电平脉冲，测量 `Echo` 上的高电平脉冲宽度。
- **模式 1（`R27` 焊接 $47\text{ k}\Omega$ 或短接）：** **自动 UART 输出。** 传感器以 9600 bps 连续输出 4 字节串口遥测数据（`0xFF`、`Data_H`、`Data_L`、`Checksum`）。
- **模式 2（`R27` 焊接 $120\text{ k}\Omega$）：** **受控 UART 输出。** 通过 UART 发送字节 `0x55` 以请求一次距离读数。

## 声速计算（模式 0）

$$ \text{Distance (cm)} = \frac{\text{Echo High Time } (\mu\text{s}) \times 0.0343}{2} $$

$$ \text{Distance (cm)} = \frac{\text{Echo High Time } (\mu\text{s})}{58.3} $$

## 接线（模式 0 - HC-SR04 模式）

| JSN-SR04T 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V | 5V | **建议 5V 供电以获得 6m 量程** |
| `GND` | | GND | GND | 系统地 |
| `Trig` | | 数字 D12 | GPIO 5 | $10\ \mu\text{s}$ 触发脉冲 |
| `Echo` | | 数字 D13 | GPIO 18 | 高电平脉冲宽度输出 |

## 示例（模式 0 - 触发 / 回波代码）

```cpp
const int trigPin = 5;
const int echoPin = 18;

void setup() {
  Serial.begin(115200);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  digitalWrite(trigPin, LOW);
}

void loop() {
  // Send 10us High pulse to Trigger pin
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // Read Echo pulse width (timeout 35ms for ~6m range)
  long duration = pulseIn(echoPin, HIGH, 35000);
  
  if (duration == 0) {
    Serial.println("JSN-SR04T Out of range / No Echo received");
  } else {
    float distance_cm = duration / 58.3;
    float distance_m = distance_cm / 100.0;

    Serial.print("Water Level / Distance: ");
    Serial.print(distance_cm); Serial.print(" cm (");
    Serial.print(distance_m); Serial.println(" m)");
  }

  delay(500);
}
```

## 常见错误

- **尝试测量 20 cm 以下的距离：** 由于 JSN-SR04T 使用单个压电换能器元件同时进行发射和接收（不同于双圆柱的 HC-SR04），机械振铃振荡会形成 **$20\text{ cm}$ 盲区**。距离小于 20 cm 的物体会返回错误的 20 cm 读数。
- **将驱动处理 PCB 浸入水中：** 只有密封的换能器圆柱和线缆是 IP68 防水的。绿色处理驱动电路板必须安装在干燥外壳内。

## 注意事项

- **JSN-SR04T 与 HC-SR04 及 AJ-SR04M 对比：** HC-SR04 使用 2 个不防水的换能器（$2\text{cm}\dots 400\text{cm}$）；JSN-SR04T 使用 1 个防水换能器（$20\text{cm}\dots 600\text{cm}$）。
