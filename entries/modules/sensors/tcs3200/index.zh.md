## 概述

**TCS3200**（TCS230 的升级版本）是由 AMS OSRAM（原 TAOS）制造的可编程颜色光-频率转换器。它将 64 个硅光电二极管组成的矩阵和电流-频率转换器集成在单个 CMOS IC 中。

$8 \times 8$ 光电二极管阵列被分为四组滤色片：16 个带**红色**滤光片的光电二极管、16 个带**绿色**滤光片、16 个带**蓝色**滤光片，以及 16 个**全色**（无滤光片）。通过数字输入引脚（`S2` 和 `S3`）选择滤光组合后，模块在 `OUT` 引脚上输出占空比 50% 的方波，其频率与所选基色的辐照度成正比。转接板上传感器周围有四个明亮的白光 LED，可为颜色分拣机器人提供均匀的物体照明。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 5.5 V DC（标称 5.0 V） |
| **输出信号** | 方波频率（占空比 50%，$0\text{ to }500\text{ kHz}$） |
| **控制输入** | `S0`、`S1`（频率缩放），`S2`、`S3`（滤色片选择） |
| **光电二极管矩阵** | 64 个光电二极管（$16 \times \text{Red}$、$16 \times \text{Green}$、$16 \times \text{Blue}$、$16 \times \text{Clear}$） |
| **板载照明** | 4 个白色聚光 LED，带 `LED` 控制引脚 |
| **工作电流** | 典型 $2\text{ mA}$（仅 IC；LED 约消耗 $40\text{ mA}$） |

## 引脚定义

```pinout
module
```

标准 8-pin 或 10-pin 转接板排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电电压（+2.7 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `S0` | 数字输入 | 输出频率缩放选择位 0 |
| 4 | `S1` | 数字输入 | 输出频率缩放选择位 1 |
| 5 | `S2` | 数字输入 | 光电二极管滤色片选择位 0 |
| 6 | `S3` | 数字输入 | 光电二极管滤色片选择位 1 |
| 7 | `OUT` | 数字输出 | 方波输出频率引脚 |
| 8 | `LED` | 数字输入 | 4 个白色 LED 的低电平 / 高电平有效控制引脚 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.7 | 5.0 | 5.5 | V | DC |
| 输出频率（全色）| $f_{out}$ | 500 | 600 | 750 | kHz | $100\%$ 缩放，$\lambda = 640\text{ nm}$ |
| 非线性度 | $E_L$ | — | 0.5%| 2.0%| — | $0\text{ to }100\text{ kHz}$ |
| 温度系数 | $TC_f$ | — | 200 | — | ppm/°C | 频率输出稳定性 |
| 红色峰值灵敏度 | $\lambda_R$ | — | 640 | — | nm | 红色滤光片峰值 |
| 绿色峰值灵敏度 | $\lambda_G$ | — | 524 | — | nm | 绿色滤光片峰值 |
| 蓝色峰值灵敏度 | $\lambda_B$ | — | 470 | — | nm | 蓝色滤光片峰值 |

## 控制逻辑表

### 滤色片选择（`S2`、`S3`）

| `S2` | `S3` | 激活的光电二极管滤光组 |
|---|---|---|
| LOW | LOW | **红色**滤光片 |
| LOW | HIGH | **蓝色**滤光片 |
| HIGH | LOW | **全色**（无滤光片） |
| HIGH | HIGH | **绿色**滤光片 |

### 输出频率缩放（`S0`、`S1`）

| `S0` | `S1` | 输出频率缩放 | 典型最大频率 |
|---|---|---|---|
| LOW | LOW | 关断 | 0 Hz |
| LOW | HIGH | 2% 缩放 | 约 10–12 kHz |
| HIGH | LOW | 20% 缩放 | 约 100–120 kHz |
| HIGH | HIGH | 100% 缩放 | 约 500–600 kHz |

> [!TIP]
> 20% 缩放（`S0`=HIGH，`S1`=LOW）是 Arduino 和 8 位微控制器最常用的设置，可将脉冲频率保持在 $120\text{ kHz}$ 以下，从而获得可靠的硬件中断计时（`pulseIn()`）。

## 接线

| TCS3200 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V | 3.3V / 5V | 为 IC 和白色 LED 供电 |
| `GND` | | GND | GND | 系统地 |
| `S0`  | | Digital D4 | GPIO 16 | 设为 HIGH |
| `S1`  | | Digital D5 | GPIO 17 | 设为 LOW（用于 20% 缩放） |
| `S2`  | | Digital D6 | GPIO 18 | 颜色选择位 0 |
| `S3`  | | Digital D7 | GPIO 19 | 颜色选择位 1 |
| `OUT` | | Digital D2 (INT0) | GPIO 4 | 频率读取引脚 |

## 示例

```cpp
#define S0 4
#define S1 5
#define S2 6
#define S3 7
#define sensorOut 2

void setup() {
  pinMode(S0, OUTPUT);
  pinMode(S1, OUTPUT);
  pinMode(S2, OUTPUT);
  pinMode(S3, OUTPUT);
  pinMode(sensorOut, INPUT);
  
  // 将频率缩放设为 20%
  digitalWrite(S0, HIGH);
  digitalWrite(S1, LOW);
  
  Serial.begin(9600);
}

void loop() {
  // 读取红色滤光频率
  digitalWrite(S2, LOW);
  digitalWrite(S3, LOW);
  int redFreq = pulseIn(sensorOut, LOW);
  
  // 读取绿色滤光频率
  digitalWrite(S2, HIGH);
  digitalWrite(S3, HIGH);
  int greenFreq = pulseIn(sensorOut, LOW);

  // 读取蓝色滤光频率
  digitalWrite(S2, LOW);
  digitalWrite(S3, HIGH);
  int blueFreq = pulseIn(sensorOut, LOW);

  Serial.print("R: "); Serial.print(redFreq);
  Serial.print(" | G: "); Serial.print(greenFreq);
  Serial.print(" | B: "); Serial.println(blueFreq);

  delay(500);
}
```

## 常见错误

- **混淆频率与周期：** `pulseIn()` 测量的是脉冲宽度周期（微秒）。周期值越小，表示颜色强度**越高**。请记住要把较低的脉冲时长映射为较高的 RGB 强度值。
- **环境光干扰：** 外部环境光会显著改变色彩平衡。请使用不透明遮光罩围绕传感器，将被测物体与室内照明隔离。

## 备注

- **TCS3200 与 TCS34725：** TCS3200 输出数字方波频率；TCS34725 使用 $I^2C$ 通信，并内置红外阻挡滤光片。
