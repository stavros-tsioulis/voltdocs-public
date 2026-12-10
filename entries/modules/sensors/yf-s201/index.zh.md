## 概述

**YF-S201** 是一款广受欢迎的 1/2 英寸（DN15）直列式液体流量传感器，广泛用于智能灌溉系统、饮水机、太阳能加热回路和家庭自动化水表。

传感器采用耐用的黑色尼龙外壳，配有标准 1/2" 外螺纹（$G1/2\text{"}$），内部包含一个嵌有永磁体的叶轮转子，与数字霍尔效应传感器隔开。当水流过腔体时，会带动涡轮旋转，使磁体经过霍尔传感器，从而在黄色信号线上产生**占空比 50% 的数字方波脉冲串**。输出脉冲频率与水流速度（$1\text{ to }30\text{ L/min}$）成正比。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 4.5 V 至 18.0 V DC（标称 5.0 V） |
| **最大水压** | $\le 1.75\text{ MPa}$（$17.5\text{ bar} / 253\text{ PSI}$） |
| **流量范围** | 1.0 L/min 至 30.0 L/min（$\pm 3\%$ 精度） |
| **脉冲特性（$F$）** | $F = 7.5 \times Q \quad (\text{where } Q = \text{L/min}, F = \text{Hz})$ |
| **每升脉冲数** | $\approx 450\text{ pulses/Liter}$ |
| **螺纹连接** | 标准 1/2" 外螺纹（$G1/2\text{"}$） |
| **输出类型** | 5V TTL 开集电极方波（需要上拉电阻） |
| **工作电流** | 5V 供电时 $15\text{ mA}$ |

## 引脚定义

```pinout
module
```

3 线颜色标识 0.1"（2.54 mm）连接器：

| 引线 | 线色 | 名称 | 类型 | 说明 |
|---|---|---|---|---|
| 1 | 红色 | `VCC` | 电源 | 供电电压输入（+4.5 V 至 +18.0 V DC） |
| 2 | 黑色 | `GND` | 电源 | 地参考（0 V） |
| 3 | 黄色 | `SIGNAL` / `OUT` | 数字输出 | 脉冲频率输出引脚（低电平有效脉冲） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 4.5 | 5.0 | 18.0 | V | DC |
| 工作电源电流 | $I_{CC}$ | — | 15 | 20 | mA | $V_{CC} = 5.0\text{ V}$ |
| 流量范围 | $Q$ | 1.0 | — | 30.0 | L/min | 清洁水 |
| 最大液体压力 | $P_{max}$ | — | — | 1.75 | MPa | 爆破压力测试 |
| 脉冲频率公式 | $F$ | — | $7.5 \times Q$| — | Hz | $Q$ 单位为升每分钟 |
| 输出高电平 | $V_{OH}$ | 4.5 | 4.8 | $V_{CC}$ | V | 通过 $10\text{ k}\Omega$ 上拉至 $V_{CC}$ |
| 输出低电平 | $V_{OL}$ | 0.0 | 0.2 | 0.4 | V | $I_{sink} = 10\text{ mA}$ |
| 液体温度范围 | $T_{water}$ | 0 | 25 | 80 | °C | 不冻结的液体 |

## 流量计算与数学

脉冲频率（$F$，单位 Hz）与流量（$Q$，单位 L/min）之间的关系由制造商经验校准曲线给出：

$$ F\text{ (Hz)} = 7.5 \times Q\text{ (L/min)} \implies Q\text{ (L/min)} = \frac{F}{7.5} $$

要计算流量和随时间累计的总量（升）：

1. **流量（$Q$）：** 在 1 秒间隔内测量脉冲数 $N$（$F = N\text{ pulses/sec}$）：

$$ \text{Flow Rate (L/min)} = \frac{\text{Pulses per Second}}{7.5} $$

2. **总量（$V$）：** 每个脉冲约对应 $\frac{1}{450}\text{ Liters} \approx 2.22\text{ mL}$：

$$ \text{Total Volume (Liters)} = \frac{\text{Cumulative Pulse Count}}{450} $$

## 接线

| YF-S201 引线 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| 红色（`VCC`） | | 5V | 5V | 由 5V 电源轨供电 |
| 黑色（`GND`） | | GND | GND | 系统地 |
| 黄色（`SIGNAL`）| | Digital D2 (INT0) | GPIO 4 | **需要 $10\text{ k}\Omega$ 上拉至 3.3V/5V** |

> [!WARNING]
> 流向与水平安装：
> - 注意**尼龙外壳上模制的箭头**，它指示了所需的水流方向。反向安装传感器会导致脉冲计数不准确。
> - 安装传感器时应使涡轮轴线保持水平，以防止气泡积聚在腔体内部。

## 示例

```cpp
const int flowPin = 2; // Arduino Uno 上的中断 0
volatile unsigned int pulseCount = 0;
float flowRateLmin = 0.0;
float totalLiters = 0.0;

void countPulse() {
  pulseCount++;
}

void setup() {
  Serial.begin(9600);
  pinMode(flowPin, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(flowPin), countPulse, RISING);
}

void loop() {
  pulseCount = 0;
  delay(1000); // 测量 1 秒内的脉冲

  // Q (L/min) = Hz / 7.5
  flowRateLmin = (pulseCount / 7.5);
  // 1 秒内增加的体积 = 流量 / 60
  totalLiters += (flowRateLmin / 60.0);

  Serial.print("Flow Rate: "); Serial.print(flowRateLmin); Serial.print(" L/min");
  Serial.print(" | Total Volume: "); Serial.print(totalLiters); Serial.println(" L");
}
```

## 常见错误

- **用压缩空气代替液体进行测试：** 用压缩空气吹动干燥的涡轮会使其超速，损坏尼龙轴承和内部轴。
- **忘记上拉电阻：** 霍尔传感器输出为开集电极。请启用微控制器内部上拉（`INPUT_PULLUP`），或添加外部 $10\text{ k}\Omega$ 电阻。

## 备注

- **YF-S201 与 YF-S401：** YF-S201 为 1/2" DN15（$1\text{--}30\text{ L/min}$）；YF-S401 为 6mm 微型管路（$0.3\text{--}6\text{ L/min}$）。
