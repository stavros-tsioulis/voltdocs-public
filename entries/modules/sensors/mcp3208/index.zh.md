## 概述

**MCP3208** 是由 Microchip Technology 制造的 12 位模数转换器（ADC）IC。它具有 8 个单端输入通道（或 4 对伪差分输入）、内部逐次逼近寄存器（SAR）架构以及 4 线 SPI 串行接口。

MCP3208 在 5 V 供电下采样率可达 **100 kSPS**（每秒千次采样），广泛用于为单板计算机（如本身没有板载 ADC 的 Raspberry Pi）增加精确的多通道模拟输入能力，以及为 10 位微控制器（如 Arduino Uno）扩展分辨率。

## 快速参考

| | |
|---|---|
| **电源电压（`VDD`）** | 2.7 V 至 5.5 V DC |
| **分辨率** | 12 位（4,096 个离散步进） |
| **通道数** | 8 个单端或 4 对伪差分 |
| **采样率** | 100 kSPS（5.0 V 时）/ 50 kSPS（2.7 V 时） |
| **接口** | SPI（SPI 模式 0,0 与模式 1,1） |
| **参考电压（`VREF`）** | $0.25\text{ V}$ 至 $V_{DD}$ |
| **活动电流消耗** | 5V 时典型 $400\ \mu\text{A}$ / 待机 $500\text{ nA}$ |

## 引脚配置（DIP-16 / SOIC-16 封装）

```pinout
module
```

```
             ┌───┴───┐
       CH0 ──┤ 1   16├─ VDD
       CH1 ──┤ 2   15├─ VREF
       CH2 ──┤ 3   14├─ AGND
       CH3 ──┤ 4   13├─ CLK
       CH4 ──┤ 5   12├─ DOUT
       CH5 ──┤ 6   11├─ DIN
       CH6 ──┤ 7   10├─ CS/SHDN
       CH7 ──┤ 8    9├─ DGND
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1–8 | `CH0`–`CH7` | 模拟输入 | 模拟输入通道 0 至 7 |
| 9 | `DGND` | 电源 | 数字地参考 |
| 10 | `CS/SHDN` | 数字输入 | 低电平有效片选与关断 |
| 11 | `DIN` | 数字输入 | SPI 数据输入（来自 MCU 的 MOSI） |
| 21 | `DOUT` | 数字输出 | SPI 数据输出（到 MCU 的 MISO） |
| 13 | `CLK` | 数字输入 | SPI 串行时钟 |
| 14 | `AGND` | 电源 | 模拟地参考 |
| 15 | `VREF` | 模拟输入 | 电压参考输入（$0.25\text{ V}$ 至 $V_{DD}$） |
| 16 | `VDD` | 电源 | 电源（+2.7 V 至 +5.5 V DC） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC 供电 |
| 参考电压 | $V_{REF}$ | 0.25 | — | $V_{DD}$ | V | 模拟参考 |
| 积分非线性 | $INL$ | -1 | $\pm 0.75$ | +1 | LSB | $V_{DD} = V_{REF} = 5.0\text{ V}$ |
| 微分非线性 | $DNL$ | -1 | $\pm 0.5$ | +1 | LSB | 无失码 |
| 时钟频率（$V_{DD}=5\text{V}$） | $f_{CLK}$ | 0.01 | — | 2.0 | MHz | 最高 100 kSPS 速率 |
| 时钟频率（$V_{DD}=2.7\text{V}$）| $f_{CLK}$ | 0.01 | — | 1.0 | MHz | 最高 50 kSPS 速率 |
| 转换时间 | $t_{conv}$ | — | 12 | 12 | clock cycles | 采样采集之后 |

## SPI 帧格式与通道选择

要采样某个通道，MCU 将 `CS` 拉低并通过 `DIN` 发送 3 个命令字节：

- **起始位：** 第一个逻辑高电平位。
- **单端/差分选择（`S/D`）：** 高 = 单端（8 通道），低 = 差分（4 对通道）。
- **通道地址（`D2`、`D1`、`D0`）：** 3 位通道选择（`000` 为 CH0，直至 `111` 为 CH7）。

传输过程中，MCP3208 对模拟通道进行采样，并在 `DOUT` 上返回 12 位数据（$D_{11}$ 至 $D_0$）。

$$ V_{in} = \frac{\text{ADC Output Code}}{4096} \times V_{REF} $$

## 接线

| MCP3208 引脚 | → | Raspberry Pi GPIO | Arduino Uno | 备注 |
|---|---|---|---|---|
| 16 (`VDD`) | | 3.3V / 5V | 5V | 需要 $0.1\ \mu\text{F}$ 去耦电容 |
| 15 (`VREF`)| | 3.3V / 5V | 5V | 模拟参考输入电源轨 |
| 14 (`AGND`)| | GND | GND | 连接到干净的模拟地 |
| 9 (`DGND`) | | GND | GND | 数字系统地 |
| 13 (`CLK`) | | GPIO 11 (SPI0_SCLK)| D13 | SPI 时钟 |
| 12 (`DOUT`)| | GPIO 9 (SPI0_MISO) | D12 | SPI MISO |
| 11 (`DIN`) | | GPIO 10 (SPI0_MOSI)| D11 | SPI MOSI |
| 10 (`CS`)   | | GPIO 8 (SPI0_CE0)  | D10 | 低电平有效片选 |

## 示例

```cpp
#include <SPI.h>

const int CS_PIN = 10;

uint16_t readADC(uint8_t channel) {
  uint8_t command = 0xC0 | ((channel & 0x07) << 3); // 起始位 (1) + 单端 (1) + D2 位
  
  SPI.beginTransaction(SPISettings(1000000, MSBFIRST, SPI_MODE0));
  digitalWrite(CS_PIN, LOW);
  
  SPI.transfer(command);
  uint8_t b1 = SPI.transfer(((channel & 0x07) & 0x03) << 6); // 发送 D1、D0
  uint8_t b2 = SPI.transfer(0x00);
  
  digitalWrite(CS_PIN, HIGH);
  SPI.endTransaction();
  
  uint16_t result = ((b1 & 0x0F) << 8) | b2;
  return result; // 0 至 4095
}

void setup() {
  Serial.begin(9600);
  pinMode(CS_PIN, OUTPUT);
  digitalWrite(CS_PIN, HIGH);
  SPI.begin();
}

void loop() {
  uint16_t raw = readADC(0); // 读取通道 0
  float voltage = (raw / 4095.0) * 5.0;

  Serial.print("CH0 Raw: "); Serial.print(raw);
  Serial.print(" | Voltage: "); Serial.print(voltage); Serial.println(" V");

  delay(500);
}
```

## 常见错误

- **`VREF` 未连接：** 该芯片需要引脚 15 上有明确的参考电压。若任其悬空，ADC 输出码将持续读到 4095。
- **忘记连接 `AGND` 和 `DGND`：** 两个地引脚都必须连接到 0V 地。在芯片附近的单一星形接地点将它们汇合，可消除模拟测量中的数字开关噪声。
- **在 3.3V 供电下让 SPI 超频：** 在 2.7V–3.3V 供电下，最大 SPI 时钟频率会从 2.0 MHz 降至 1.0 MHz。在 3.3V 下以 $>1.0\text{ MHz}$ 的时钟速度运行会导致 `DOUT` 数据位错误。

## 备注

- **MCP3008 与 MCP3208 对比：** MCP3008 是 10 位版本（1,024 步）；MCP3208 提供 12 位分辨率（4,096 步），引脚排列完全相同。
