## 概述

**MAX4466** 是 Maxim Integrated（现为 Analog Devices）制造的超低功耗、低噪声运算放大器，专门针对驻极体电容麦克风（ECM）放大而优化。它安装在小巧的 3 引脚扩展板上，配有 $20\text{ Hz to }20\text{ kHz}$ 驻极体麦克风咪头和 multiturn 微调电位器，可将声压波转换为模拟音频电压波形。

MAX4466 具有业界领先的电源抑制比（**PSRR 达 112 dB**），能有效抑制微控制器电源轨产生的电源纹波和数字开关噪声。其单端模拟输出引脚（`OUT`）产生以 $\frac{V_{CC}}{2}$ 为中心的交流音频波形（3.3V 供电时为 $1.65\text{V}$），非常适合微控制器声级计、FFT 音频频谱可视化以及语音响应类项目。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.4 V 至 5.5 V DC（标称 3.3 V） |
| **输出信号** | 以 $\frac{V_{CC}}{2}$ 为中心的模拟交流音频波形 |
| **增益范围** | 通过背面微调电位器在 25x 至 125x 之间可调 |
| **电源抑制比（PSRR）**| 112 dB（在不干净电源轨上具有出色的噪声抑制） |
| **增益带宽积** | 600 kHz |
| **电源电流** | 活动超低 $24\ \mu\text{A}$ / 关断 $5\text{ nA}$ |

## 引脚图

```pinout
module
```

标准 3 引脚 0.1"（2.54 mm）排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（+2.4 V 至 +5.5 V DC；推荐 3.3V） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `OUT` | 模拟输出 | 以 $V_{CC}/2$ 为中心的模拟交流音频电压输出 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.4 | 3.3 / 5.0 | 5.5 | V | DC |
| 活动电流 | $I_{CC}$ | — | 24 | 35 | µA | $V_{CC} = 3.3\text{ V}$ |
| 关断电流 | $I_{SHDN}$ | — | 5 | 500 | nA | 关断模式 |
| PSRR（$f = 1\text{ kHz}$） | $PSRR$ | 90 | 112 | — | dB | 电源纹波抑制 |
| 输出电压摆幅 | $V_{out\_pp}$| $V_{SS}+0.05$| — | $V_{DD}-0.05$| V | 峰峰值摆幅 |
| 直流中点偏置 | $V_{bias}$ | — | $V_{CC}/2$ | — | V | 静态直流电压 |
| 频率响应 | $BW$ | 20 | — | 20000 | Hz | 可听频率范围 |

## 增益调节与音频波形计算

增益由扩展板背面的多圈微调电位器设定：

- **完全逆时针：** 最小增益（$\approx 25\times$）。适用于嘈杂环境或近距离说话。
- **完全顺时针：** 最大增益（$\approx 125\times$）。适用于安静的环境声或轻声耳语。

`OUT` 信号围绕直流偏置电压（3.3V 供电时为 $1.65\text{V}$）上下振荡：

$$ v_{audio}(t) = \frac{V_{CC}}{2} + A_{gain} \times v_{mic}(t) $$

峰峰值声音幅度 $V_{pp}$ 可通过在 $50\text{ ms}$ 窗口（$40\text{ Hz}$ 声波的 2 个完整周期）内对 ADC 采样来计算：

$$ V_{pp} = V_{max} - V_{min} $$

## 接线

| MAX4466 引脚 | → | Arduino（5V 系统） | ESP32（3.3V 系统） | 备注 |
|---|---|---|---|---|
| `VCC` | | 3.3V 引脚 | 3.3V 引脚 | **使用干净的 3.3V 电源轨供电** |
| `GND` | | GND | GND | 系统地 |
| `OUT` | | 模拟引脚 A0 | VP / GPIO36 (ADC1) | 直接连接到 ADC |

> [!TIP]
> 无噪声电源轨：
> 请使用**稳压 3.3V 电源轨**为 MAX4466 供电，而不要使用有噪声的 5V 电源轨（后者带有 USB / Wi-Fi 开关噪声）。

## 示例（峰峰值声级检测器）

```cpp
const int sampleWindow = 50; // 采样窗口宽度，单位 mS（50 mS = 20Hz）
unsigned int sample;

void setup() {
  Serial.begin(9600);
}

void loop() {
  unsigned long startMillis = millis();
  unsigned int peakToPeak = 0;

  unsigned int signalMax = 0;
  unsigned int signalMin = 1024;

  // 采集 50 ms 数据
  while (millis() - startMillis < sampleWindow) {
    sample = analogRead(A0);
    if (sample < 1024) {
      if (sample > signalMax) {
        signalMax = sample; // 保存最大电平
      }
      if (sample < signalMin) {
        signalMin = sample; // 保存最小电平
      }
    }
  }

  peakToPeak = signalMax - signalMin; // max - min = 峰峰值幅度
  float volts = (peakToPeak * 3.3) / 1024.0; // 转换为伏特

  Serial.print("Sound Amplitude Volts: ");
  Serial.println(volts);

  delay(100);
}
```

## 常见错误

- **期望线路级 / 耳机级输出直接驱动扬声器：** MAX4466 输出的是供微控制器 ADC 或前置放大器使用的低功率模拟电压信号；它**不能直接驱动 $8\ \Omega$ 扬声器**。
- **音频处理时采样过慢：** 奈奎斯特采样要求 ADC 采样率至少为目标频率的 $2\times$（例如 $8\text{ kHz}$ 音频带宽需要 $16\text{ kHz}$ 采样率）。进行 FFT 频谱分析时，请使用 DMA 或快速 ADC 中断。

## 备注

- **MAX4466 与 MAX9814 对比：** MAX4466 通过电位器手动调节增益；MAX9814 包含自动增益控制（AGC），可自动平衡微弱与响亮的声音。
