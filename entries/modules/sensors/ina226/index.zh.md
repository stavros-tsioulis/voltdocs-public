## 概述

**INA226** 是 Texas Instruments 生产的 16 位高精度双向电流和功率监测 IC。它通过 $I^2C$ / SMBus 接口通信，同时测量分流电阻上的差分压降和共模总线电压，并在内部相乘计算出以瓦特为单位的功率。

INA226 超越了广受欢迎的 12 位 INA219，具有 16 位 ADC 分辨率（分流 LSB $2.5\ \mu\text{V}$，总线 LSB $1.25\ \text{mV}$）、极低的失调电压（最大 $<10\ \mu\text{V}$）、最高 **36 V** 的高侧或低侧检测能力，以及 16 种可配置的 $I^2C$ 地址组合。它被广泛用于高精度电池电量计、太阳能充电控制器和 ESPHome 功率计。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 5.5 V DC |
| **总线电压范围（`VBUS`）** | 0 V 至 36 V DC（与供电电压 `VCC` 无关） |
| **分流满量程范围** | $\pm 81.92\text{ mV}$ 差分（$2.5\ \mu\text{V}$ LSB） |
| **分辨率** | 16 位 ADC |
| **失调电压** | 最大 $10\ \mu\text{V}$（比 INA219 低 $10\times$） |
| **增益误差** | 最大 $0.1\%$ |
| **接口** | $I^2C$（快速模式最高 400 kHz，高速模式最高 3.4 MHz） |
| **默认 $I^2C$ 地址** | `0x40`（$A_0, A_1 \to \text{GND}$） |
| **工作电流** | 工作时 $330\ \mu\text{A}$ / 掉电 $2\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

转接模块排针与大电流接线端子：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 逻辑电源（+2.7 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `ALERT` | 数字输出 | 开漏可编程报警 / 中断引脚 |
| 6 | `IN+` / `VIN+` | 模拟输入 | 高侧分流电压正测量引脚 |
| 7 | `IN-` / `VIN-` | 模拟输入 | 高侧分流电压负测量引脚 |
| 8 | `VBUS` | 模拟输入 | 总线电压检测输入（0 至 36V DC） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 共模总线电压| $V_{CM}$ | 0 | — | 36.0 | V | 高侧或低侧 |
| 满量程分流电压| $V_{SENSE}$| -81.92 | — | +81.92 | mV | 双向 |
| 分流 LSB 大小 | $LSB_{shunt}$| — | 2.5 | — | µV | 16 位有符号 |
| 总线 LSB 大小 | $LSB_{bus}$ | — | 1.25 | — | mV | 16 位无符号 |
| 总线电压最大误差 | $E_{bus}$ | -0.1% | $\pm 0.02\%$| +0.1%| — | 全温度范围 |
| 转换时间 | $t_{conv}$ | 140 | 1100 | 8244 | µs | 每个采样可配置 |

## 内部计算与寄存器计算

1. **电流校准寄存器（`0x05`）：**

$$ \text{Current\_LSB} = \frac{\text{Maximum Expected Current}}{2^{15}} = \frac{I_{max}}{32768} $$

$$ \text{CAL} = \text{trunc}\left( \frac{0.00512}{\text{Current\_LSB} \times R_{shunt}} \right) $$

2. **电流寄存器（`0x04`）：**

$$ \text{Current (A)} = \text{Raw Current Register Code} \times \text{Current\_LSB} $$

3. **功率寄存器（`0x03`）：**

$$ \text{Power (W)} = 25 \times \text{Raw Power Register Code} \times \text{Current\_LSB} $$

## 接线（高侧检测配置）

| INA226 引脚 | → | 电源电路 / MCU | 备注 |
|---|---|---|---|
| `VIN+` | | 连接到正电源（+） | 最高 +36V DC |
| `VIN-` | | 连接到负载正极 | 经过 $0.1\ \Omega$ 或 $0.01\ \Omega$ 分流器之后 |
| `VBUS` | | 连接到 `VIN+` 或 `VIN-` | 总线电压监测轨 |
| `VCC`  | | MCU 3.3V / 5V 电源轨 | 逻辑电源 |
| `GND`  | | MCU GND 和负载地 | 公共地 |
| `SCL`  | | MCU SCL 引脚 | $I^2C$ 时钟 |
| `SDA`  | | MCU SDA 引脚 | $I^2C$ 数据 |

## 示例（Arduino / ESP32 INA226 库）

```cpp
#include <Wire.h>
#include <INA226_WE.h>

#define I2C_ADDRESS 0x40

INA226_WE ina226 = INA226_WE(I2C_ADDRESS);

void setup() {
  Serial.begin(115200);
  Wire.begin();

  if(!ina226.init()){
    Serial.println("Failed to find INA226 chip!");
    while(1);
  }

  // Set shunt resistor value (0.1 ohm) and max expected current (0.8A)
  ina226.setResistorRange(0.1, 0.8);
  ina226.setAverage(INA226_AVERAGES_16); // 16-sample averaging
  
  Serial.println("INA226 initialized successfully.");
}

void loop() {
  float shuntVoltage_mV = ina226.getShuntVoltage_mV();
  float busVoltage_V = ina226.getBusVoltage_V();
  float current_mA = ina226.getCurrent_mA();
  float power_mW = ina226.getBusPower();

  Serial.print("Bus Voltage: "); Serial.print(busVoltage_V); Serial.print(" V\t");
  Serial.print("Current: "); Serial.print(current_mA); Serial.print(" mA\t");
  Serial.print("Power: "); Serial.print(power_mW); Serial.println(" mW");

  delay(500);
}
```

## 常见错误

- **超过 $\pm 81.92\text{ mV}$ 的分流电压限制：** 使用标准的板载 $0.1\ \Omega$ 分流电阻时，最大可测电流为 $0.8192\text{ A}$。对于高达 $10\text{ A}$ 或 $20\text{ A}$ 的电流，请将分流电阻更换为 $0.005\ \Omega$ 或 $0.002\ \Omega$。
- **忘记写入校准寄存器（`0x05`）：** 与电压读数不同，在向寄存器 `0x05` 写入有效的 `CAL` 值之前，读取电流和功率寄存器会返回零。

## 注意事项

- **INA226 与 INA219 对比：** INA226 具有 16 位分辨率（$10\ \mu\text{V}$ 失调），而 INA219 为 12 位分辨率（$100\ \mu\text{V}$ 失调）；INA226 支持 36V 总线电压，而 INA219 为 26V。
