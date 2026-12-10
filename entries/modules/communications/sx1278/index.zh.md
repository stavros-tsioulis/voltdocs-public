## 概述

**SX1278** 是 Semtech 生产的远距离、低功耗无线收发器 IC。它以广受欢迎的 breakout 模块（如 **AI-Thinker Ra-02**）形式在市面上出售，工作在 **433 MHz** 免许可 ISM 频段。

SX1278 采用 Semtech 获得专利的 **LoRa（Long Range）** 啁啾扩频（CSS）调制，可实现低至 **$-148\text{ dBm}$** 的极高接收灵敏度，同时提供高达 **$+20\text{ dBm}$（$100\text{ mW}$）** 的发射功率。这使其可在农村环境中通过 SPI 总线实现超过 **$5\text{ to }10\text{ kilometers}$** 的稳健视距无线通信链路，性能优于传统 FSK/GFSK 无线模块。

## 快速参考

| | |
|---|---|
| **工作电压（`VDD`）** | 1.8 V 至 3.7 V DC（标称 3.3 V） |
| **标称频率** | 433 MHz ISM 频段（可配置 137 MHz 至 525 MHz） |
| **调制方式** | LoRa、FSK、GFSK、MSK、GMSK、OOK |
| **接口** | SPI（模式 0,0，最高 10 MHz） |
| **发射功率** | 可编程至 $+20\text{ dBm}$（$100\text{ mW}$） |
| **接收灵敏度** | 低至 $-148\text{ dBm}$（扩频因子 12 时） |
| **数据包缓冲区** | 256 字节双端口 SRAM TX/RX FIFO |
| **I/O 容限** | 3.3V 逻辑（用于 5V Arduino 时需电平转换器） |

## 引脚（AI-Thinker Ra-02 模块排针）

```pinout
module
```

```
             ┌───────────┐
         GND ─┤ 1      16├─ GND
        3.3V ─┤ 2      15├─ DIO1 / DIO2
       RESET ─┤ 3      14├─ DIO0
        DIO0 ─┤ 4      13├─ MISO
        DIO1 ─┤ 5      12├─ MOSI
        DIO2 ─┤ 6      11├─ SCK
        DIO3 ─┤ 7      10├─ NSS / CS
        GND  ─┤ 8       9├─ GND
             └───────────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1、8、9、16 | `GND` | 电源 | 接地参考（0 V） |
| 2 | `3.3V` | 电源 | 电源输入（+1.8 V 至 +3.7 V DC） |
| 3 | `RESET` | 数字输入 | 低电平有效硬件复位引脚 |
| 4 | `DIO0` | 数字输出 | 中断 0（接收完成 / 发送完成触发） |
| 10 | `NSS` / `CS` | 数字输入 | 低电平有效 SPI 片选 |
| 11 | `SCK` | 数字输入 | SPI 时钟输入 |
| 12 | `MOSI` | 数字输入 | SPI 主机输出从机输入 |
| 13 | `MISO` | 数字输出 | SPI 主机输入从机输出 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 1.8 | 3.3 | 3.7 | V | 直流电源轨 |
| 发射电流（+20dBm）| $I_{tx\_20}$ | — | 120 | 140 | mA | 最大功率发射（+20 dBm） |
| 发射电流（+13dBm）| $I_{tx\_13}$ | — | 29 | 35 | mA | 标准功率发射 |
| 接收电流 | $I_{rx}$ | — | 12.1 | 14.0 | mA | 主动接收模式 |
| 休眠电流 | $I_{sleep}$ | — | 0.2 | 1.0 | µA | 休眠模式 |
| 扩频因子（SF） | $SF$ | 6 | — | 12 | — | 可编程啁啾因子 |
| 带宽（BW） | $BW$ | 7.8 | 125 | 500 | kHz | 信号带宽 |

## LoRa 调制参数与距离计算

1. **扩频因子（SF 6 至 12）：** SF 值越高，接收灵敏度和链路距离越大，但数据速率更低、空中时间更长。
2. **带宽（BW 125/250/500 kHz）：** 带宽越宽数据吞吐量越高；带宽越窄信号距离越远。
3. **编码率（CR 4/5 至 4/8）：** 前向纠错（FEC）率。

$$ \text{Data Rate (bps)} = SF \times \frac{BW}{2^{SF}} \times CR $$

## 接线

| SX1278（Ra-02）引脚 | → | Arduino Uno（经电平转换器） | ESP32 | 备注 |
|---|---|---|---|---|
| `3.3V` | | 3.3V 电源轨 | 3.3V | **切勿连接到 5V** |
| `GND`  | | GND | GND | 共用系统地 |
| `NSS`（CS） | | 数字 D10 | GPIO 5 | SPI 片选 |
| `SCK`  | | 数字 D13 | GPIO 18 | SPI 时钟 |
| `MOSI` | | 数字 D11 | GPIO 23 | SPI MOSI |
| `MISO` | | 数字 D12 | GPIO 19 | SPI MISO |
| `DIO0` | | 数字 D2（INT0） | GPIO 2 | 接收 / 发送中断触发 |
| `RESET`| | 数字 D9 | GPIO 14 | 硬件复位 |

> [!WARNING]
> 无天线发射警告：
> - 当 IPEX 连接器或 SMA 引脚上没有连接天线时，切勿让 SX1278 发射。将 $+20\text{ dBm}$ 的功率发射到开路负载会引起射频能量反射，从而损坏板载功率放大器（PA）。

## 示例（Sandeep Mistry 的 Arduino `LoRa.h` 库）

```cpp
#include <SPI.h>
#include <LoRa.h>

#define SCK 18
#define MISO 19
#define MOSI 23
#define SS 5
#define RST 14
#define DIO0 2

void setup() {
  Serial.begin(115200);
  while (!Serial);

  Serial.println("SX1278 LoRa Transmitter Test");

  // Configure SPI pins for ESP32
  SPI.begin(SCK, MISO, MOSI, SS);
  LoRa.setPins(SS, RST, DIO0);

  // Initialize at 433 MHz
  if (!LoRa.begin(433E6)) {
    Serial.println("Starting LoRa failed! Check wiring & antenna.");
    while (1);
  }

  // Set transmit power to +17 dBm
  LoRa.setTxPower(17);
  Serial.println("SX1278 LoRa initialized at 433 MHz.");
}

int counter = 0;

void loop() {
  Serial.print("Sending packet: "); Serial.println(counter);

  LoRa.beginPacket();
  LoRa.print("VoltDocs Telemetry #");
  LoRa.print(counter);
  LoRa.endPacket();

  counter++;
  delay(5000);
}
```

## 常见错误

- **将 5V 逻辑直接连接到 SPI 引脚：** SX1278 采用 3.3V 逻辑。将 5V Arduino 的 SPI 信号直接连接到 `NSS`、`SCK` 或 `MOSI` 会损坏芯片。请使用电阻分压器或双向逻辑电平转换器。
- **混淆 433 MHz（SX1278）与 868/915 MHz（SX1276）版本：** SX1278 专门针对 433 MHz 调谐。试图在 868 MHz 或 915 MHz 发射会因内部射频匹配网络失配而导致极大的功率损耗。

## 备注

- **SX1278 与 SX1276 与 RFM95W：** SX1278 针对 433 MHz 优化；SX1276 / RFM95W 针对 868 MHz（欧洲）和 915 MHz（美洲）优化。
