## 概述

**MAX31865** 是由 Maxim Integrated（Analog Devices）制造的高精度 15 位电阻转数字转换器。它专为连接**铂电阻温度检测器（PT100 和 PT1000 RTD）**而设计，用单个数字 SPI IC 取代复杂的模拟仪表运放电路。

MAX31865 支持 **2 线、3 线和 4 线 RTD 配置**，在极端温度范围（**$-200^\circ\text{C}$ 至 $+850^\circ\text{C}$**）内可实现 **$0.03125^\circ\text{C}$** 的超精细分辨率（每 LSB $0.0009765625\ \Omega$）。它内置故障检测功能（可检测 RTD 元件开路、对地/$V_{CC}$ 短路以及超范围温度）。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（扩展板包含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 3.0 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | SPI（模式 1 或模式 3，最高 5 MHz） |
| **支持的 RTD 类型** | PT100（$0^\circ\text{C}$ 时标称 $100\ \Omega$）与 PT1000（$0^\circ\text{C}$ 时标称 $1000\ \Omega$） |
| **接线模式** | 2 线、3 线和 4 线 RTD 探头连接 |
| **ADC 分辨率** | 15 位 Delta-Sigma ADC（LSB 为 $0.03125^\circ\text{C}$） |
| **温度精度** | 总精度 $\pm 0.5^\circ\text{C}$（覆盖完整的 $-200^\circ\text{C} \dots +850^\circ\text{C}$ 范围） |
| **故障检测** | 检测 RTD 导线开路、对 GND 短路、对 VCC 短路以及超范围阈值 |
| **参考电阻（$R_{REF}$）** | PT100 使用 $400\ \Omega$ 或 $430\ \Omega$（PT1000 使用 $4000\ \Omega$ 或 $4300\ \Omega$） |

## 引脚图

```pinout
module
```

扩展板模块排针与接线端子：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `3V3` | 电源输出 | 稳压 3.3V 电源输出引脚 |
| 4 | `SDO` / `MISO` | 数字输出 | SPI 主机输入从机输出 |
| 5 | `SDI` / `MOSI` | 数字输入 | SPI 主机输出从机输入 |
| 6 | `CS` | 数字输入 | 低电平有效 SPI 片选 |
| 7 | `CLK` / `SCLK` | 数字输入 | SPI 串行时钟 |
| 8 | `RDY` | 数字输出 | 低电平有效数据就绪中断输出引脚 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电流 | $I_{CC}$ | — | 2.0 | 3.5 | mA | 活动转换模式 |
| 关断电流 | $I_{sd}$ | — | 1.0 | 10.0 | µA | 软件关断 |
| ADC 分辨率 | $Res_{ADC}$| — | 15 | — | bits | 二进制补码 15 位字 |
| 标称电阻（PT100） | $R_0$ | — | 100 | — | Ω | $0^\circ\text{C}$ 时的电阻 |
| 参考电阻（PT100） | $R_{REF}$| 400 | 430 | 430 | Ω | 精密 $0.1\%$ 参考电阻 |
| 转换时间 | $t_{conv}$ | 21 | 52 | 62 | ms | 50 Hz / 60 Hz 抑制模式 |

## RTD 电阻与温度计算

1. **计算 RTD 电阻（$R_{RTD}$）：**

$$ R_{RTD} = \left( \frac{\text{15-bit Raw ADC Register Value}}{32768} \right) \times R_{REF} $$

2. **Callendar-Van Dusen 方程（$T \ge 0^\circ\text{C}$）：**

$$ R_{RTD}(T) = R_0 \cdot \left( 1 + A \cdot T + B \cdot T^2 \right) $$

其中 $A = 3.9083 \times 10^{-3}\ ^\circ\text{C}^{-1}$，$B = -5.775 \times 10^{-7}\ ^\circ\text{C}^{-2}$。

$$ T (^\circ\text{C}) = \frac{-A + \sqrt{A^2 - 4B \left( 1 - \frac{R_{RTD}}{R_0} \right)}}{2B} $$

## 接线（3 线 PT100 探头）

| MAX31865 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `CS`  | | 数字 D10 | GPIO 5 | SPI 片选 |
| `SDI` (MOSI) | | 数字 D11 | GPIO 23 | SPI MOSI |
| `SDO` (MISO) | | 数字 D12 | GPIO 19 | SPI MISO |
| `CLK` (SCLK) | | 数字 D13 | GPIO 18 | SPI 时钟 |

> [!IMPORTANT]
> 焊盘跳线配置（2 线 / 3 线 / 4 线）：
> - **3 线 RTD 探头（最常见）：** 切断 `24` 焊盘之间的细走线，将 `3` 焊盘焊闭，并将 `2/3 Wire` 跳线焊盘焊闭。将 2 根匹配的导线接到 `RTD+`/`F+`，1 根导线接到 `RTD-`。
> - **2 线 RTD 探头：** 将 `24` 跳线焊盘焊闭，并把端子 `F+` 与 `RTD+`、`F-` 与 `RTD-` 短接。

## 示例（Adafruit_MAX31865 库）

```cpp
#include <Adafruit_MAX31865.h>

// 使用硬件 SPI，CS 接引脚 10
Adafruit_MAX31865 thermo = Adafruit_MAX31865(10);

// 设置参考电阻（PT100 使用 430 欧姆）
#define RREF 430.0
// 设置 0°C 标称电阻（PT100 使用 100 欧姆）
#define RNOMINAL 100.0

void setup() {
  Serial.begin(115200);
  Serial.println("Adafruit MAX31865 PT100 RTD Test");

  thermo.begin(MAX31865_3WIRE); // 配置为 3 线 PT100
}

void loop() {
  uint16_t rtd = thermo.readRTD();
  float ratio = rtd / 32768.0;
  float resistance = RREF * ratio;
  float temp = thermo.temperature(RNOMINAL, RREF);

  Serial.print("RTD Raw ADC: "); Serial.print(rtd);
  Serial.print(" | Resistance: "); Serial.print(resistance); Serial.print(" Ω");
  Serial.print(" | Temperature: "); Serial.print(temp); Serial.println(" °C");

  // 检查故障
  uint8_t fault = thermo.readFault();
  if (fault) {
    Serial.print("Fault 0x"); Serial.println(fault, HEX);
    thermo.clearFault();
  }

  delay(1000);
}
```

## 常见错误

- **软件中的 $R_{REF}$ 值不匹配：** 标准的 Adafruit/通用扩展板为 PT100 使用 **$430\ \Omega$ 参考电阻（$R_{REF}=430.0$）**。在代码中设置 $R_{REF}=400.0$ 会引入 $+7^\circ\text{C}$ 的测量误差。
- **导线跳线选择错误：** 未按实际连接的 PT100 探头配置 2 线 / 3 线 PCB 焊接跳线，会导致持续出现 `RTD INLOW` 或 `RTD INHIGH` 故障标志。

## 备注

- **MAX31865 与 MAX31855 对比：** MAX31865 连接 RTD（PT100/PT1000）；MAX31855 连接热电偶（K 型）。
