## 概述

**RDA5807M**（以及 RDA5807FP、RDA5807NN 等变体）是 RDA Microelectronics 生产的单芯片 CMOS 立体声 FM 广播收音接收 IC。它以超紧凑的 10 引脚 RRD-102 breakout 模块形式出售，可调谐 **50 MHz 至 108 MHz** 的 FM 广播频率（覆盖美国、欧洲和日本 FM 广播波段）。

RDA5807M 集成了全数字合成器、中频选择性、数字自动增益控制（AGC）、RDS/RBDS 无线电文本解调器、可编程低音增强和内部 $32.768\text{ kHz}$ 时钟驱动器，可通过 $I^2C$ 总线输出模拟立体声音频，直接驱动 $32\ \Omega$ 耳机或音频功率放大器。它广泛用于 DIY FM 收音机、闹钟和复古手提音响项目。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$（最高 400 kHz） |
| **直接寄存器地址** | `0x11`（随机访问寄存器模式） |
| **顺序寄存器地址** | `0x10`（兼容传统 TEA5767 模式） |
| **FM 频率范围** | 50.0 MHz 至 108.0 MHz（全球 FM） |
| **频道间隔** | 25 kHz、50 kHz、100 kHz 或 200 kHz |
| **音频特性** | 立体声/单声道模式、数字音量（0–15）、低音增强、静音 |
| **数据解码** | 集成 RDS / RBDS（无线电数据系统文本与电台 ID） |
| **直接驱动耳机** | 板载驱动器可输出 $32\ \Omega$ 耳机音频 |

## 引脚（RRD-102 模块 10 引脚排针）

```pinout
module
```

```
        ┌───────────────────┐
        │  [RDA5807M IC]   │
        │  [32.768kHz XTAL] │
        └─┬─┬─┬─┬─┬─┬─┬─┬─┬─┘
          1 2 3 4 5 6 7 8 9 10
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 2 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 3 | `GND` | 电源 | 接地参考（0 V） |
| 4 | `NC` | 未使用 | 无连接 |
| 5 | `VCC` | 电源 | 电源输入（+2.7 V 至 +3.6 V DC） |
| 6 | `GND` | 电源 | 接地参考（0 V） |
| 7 | `ROUT` | 模拟输出 | 右声道音频输出 |
| 8 | `LOUT` | 模拟输出 | 左声道音频输出 |
| 9 | `GND` | 电源 | 音频接地参考 |
| 10 | `ANT` | 模拟输入 | FM 天线连接（连接 75 cm 导线天线） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.7 | 3.3 | 3.6 | V | DC |
| 工作电源电流 | $I_{CC}$ | — | 20 | 25 | mA | $V_{CC} = 3.3\text{ V}$，音量最大 |
| 掉电电流 | $I_{pd}$ | — | 5 | 15 | µA | 关断模式 |
| 灵敏度 | $S_{sens}$ | — | 1.5 | 2.0 | µV | $S/N = 26\text{ dB}$ |
| 音频输出电压 | $V_{audio}$| — | 100 | 150 | mV RMS| $32\ \Omega$ 负载 |
| 声道分离度 | $CS$ | 30 | 35 | — | dB | 立体声分离度 |
| 信噪比 | $SNR$ | 55 | 60 | — | dB | 在 50–108 MHz 范围内测量 |

## $I^2C$ 寄存器访问模式

RDA5807M 支持两种不同的 $I^2C$ 通信模式：

1. **直接模式（`0x11` 地址）：** 可读写特定的 16 位寄存器（例如 `0x02` 为基本控制、`0x03` 为频率频道调谐、`0x05` 为音量和低音增强）。
2. **顺序模式（`0x10` 地址）：** 兼容传统 TEA5767 FM 芯片。写入从寄存器 `0x02` 开始并自动递增。

### 频率计算（频道寄存器 `0x03`）

$$ \text{Frequency (MHz)} = \text{Bottom\_Freq} + \left( \text{CHAN} \times \text{Channel\_Space} \right) $$

对于标准的美国/欧洲调谐（$\text{Bottom\_Freq} = 87.0\text{ MHz}$，$\text{Space} = 100\text{ kHz}$）：

$$ \text{CHAN} = (\text{Target\_Freq\_MHz} - 87.0) \times 10 $$

## 接线

| RDA5807 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| 5（`VCC`） | | 3.3V | 3.3V | **切勿连接到 5V** |
| 3、6、9（`GND`）| | GND | GND | 共用系统地 |
| 1（`SDA`） | | A4 | GPIO 21 | $I^2C$ 数据 |
| 2（`SCL`） | | A5 | GPIO 22 | $I^2C$ 时钟 |
| 10（`ANT`）| | 75 cm 导线 | 75 cm 导线 | 伸出 1/4 波长导线天线 |
| 7、8（`ROUT/LOUT`）| | 3.5mm 耳机插座 / PAM8403 功放输入 | 音频输出引脚 |

## 示例（Arduino Radio 库）

```cpp
#include <Wire.h>
#include <radio.h>
#include <RDA5807M.h>

#define FIX_BAND RADIO_BAND_FM
#define FIX_STATION 10150 // 101.5 MHz FM

RDA5807M radio;

void setup() {
  Serial.begin(9600);
  Wire.begin();

  Serial.println("Initializing RDA5807M FM Radio...");
  
  if (!radio.initWire(Wire)) {
    Serial.println("RDA5807M not responding!");
    while(1);
  }

  radio.setBand(FIX_BAND);
  radio.setFrequency(FIX_STATION);
  radio.setVolume(10); // 0 to 15
  radio.setMono(false); // Enable Stereo
  radio.setBassBoost(true); // Enable Bass Boost

  Serial.print("Tuned to "); Serial.print(FIX_STATION / 100.0); Serial.println(" MHz FM");
}

void loop() {
  // Read RDS Radio Text if available
  char buffer[32];
  radio.formatFrequency(buffer, sizeof(buffer));
  delay(2000);
}
```

## 常见错误

- **将 `VCC` 连接到 5V：** 最大电源额定值为 3.6V。供给 5V 会损坏芯片。
- **忘记天线导线：** 引脚 10 不接天线导线工作时会产生严重的静电噪声，无法锁定 FM 电台。请连接一段 $75\text{ cm}$（约 30 英寸）长的绝缘铜线。

## 备注

- **RDA5807 与 TEA5767 与 SI4703：** RDA5807 更便宜，集成 RDS 解码，且无需外部运放即可直接驱动 $32\ \Omega$ 耳机。
