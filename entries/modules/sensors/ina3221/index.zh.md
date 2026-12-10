## 概述

**INA3221** 是 Texas Instruments 生产的三通道高侧电流和总线电压监测 IC。它安装在带有 3 组螺丝接线端子的紫色或黑色转接板上，可**同时测量三个独立电源轨**的电流、电压和功率（例如在单个系统中监测 3.3V、5V 和 12V 电源轨）。

INA3221 配有 3 个板载 **$0.1\ \Omega\ (100\ \text{m}\Omega)$ 精密分流电阻**，可测量 **$0\text{V}$ 至 $26\text{V}$ DC** 的总线电压，以及每通道高达 **$\pm 3.2\text{ Amperes}$** 的双向电流，ADC 分辨率为 13 位。它通过 $I^2C$ 总线通信（默认 **`0x40`**，可配置 4 个地址），并包含硬件报警输出（`CRITICAL`、`WARNING`）。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 5.5 V DC（标称 3.3 V 或 5.0 V） |
| **监测总线电压（`VBUS`）**| 0 V 至 26 V DC（所有 3 个通道） |
| **接口** | $I^2C$ / SMBus（最高 2.4 MHz） |
| **默认 $I^2C$ 地址** | `0x40`（可通过 A0 引脚配置为 `0x40` 至 `0x43`） |
| **通道数量** | 3 个独立的高侧测量通道 |
| **板载分流电阻** | 每通道 $0.1\ \Omega\ (100\ \text{m}\Omega)$ |
| **最大电流范围** | 每通道 $\pm 3.2\text{ A}$（分流电压 $\pm 163.84\text{ mV}$） |
| **分流 ADC 分辨率** | 13 位（电压步进 $40\ \mu\text{V}$ LSB） |
| **总线 ADC 分辨率** | 13 位（电压步进 $8\ \text{mV}$ LSB） |
| **硬件报警** | `CRITICAL`、`WARNING`、`PV`（电源有效）开漏输出引脚 |

## 引脚分布

```pinout module
```

转接板排针与接线端子：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+2.7 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `A0`  | 数字输入 | $I^2C$ 地址选择引脚 |
| 6 | `CRI` | 数字输出 | 低电平有效的严重过流中断 |
| 7 | `WAR` | 数字输出 | 低电平有效的警告过流中断 |
| 8 | `PV`  | 数字输出 | 电源有效状态输出 |
| `CH1`、`CH2`、`CH3` | 螺丝端子 | 电源输入/输出 | 电源轨 1、2、3 的高侧电流检测端子 |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 工作供电电流 | $I_{CC}$ | — | 350 | 550 | µA | 3 通道主动采样 |
| 掉电电流 | $I_{pd}$ | — | 5.0 | 10.0 | µA | 软件关断模式 |
| 总线电压范围 | $V_{BUS}$ | 0 | — | 26 | V | 共模输入范围 |
| 最大分流电压 | $V_{SHUNT}$| -163.84| — | +163.84| mV | 满量程差分输入 |
| 分流电压 LSB | $LSB_{shunt}$| — | 40 | — | µV | 13 位 ADC 步进 |
| 总线电压 LSB | $LSB_{bus}$ | — | 8 | — | mV | 13 位 ADC 步进 |

## 计算与电流换算

使用出厂安装的 $R_{SHUNT} = 0.1\ \Omega$：

1. **计算通道电流（$I_{CH}$）：**

$$ I_{CH}\text{ (A)} = \frac{V_{SHUNT}}{R_{SHUNT}} = \frac{V_{SHUNT}\text{ (mV)}}{100\ \text{m}\Omega} $$

2. **计算通道功率（$P_{CH}$）：**

$$ P_{CH}\text{ (W)} = V_{BUS}\text{ (V)} \times I_{CH}\text{ (A)} $$

## 接线

| INA3221 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Beelan INA3221 Arduino 库）

```cpp
#include <Wire.h>
#include <INA3221.h>

// Set I2C Address 0x40
INA3221 ina3221(INA3221_ADDR40_GND);

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("TI INA3221 Triple Power Monitor Test");

  ina3221.begin();
  ina3221.reset();
}

void loop() {
  for (int ch = 1; ch <= 3; ch++) {
    float busVolts = ina3221.getBusVoltage(ch);
    float current_mA = ina3221.getCurrent_mA(ch);

    Serial.print("CH"); Serial.print(ch);
    Serial.print(" Voltage: "); Serial.print(busVolts); Serial.print(" V | ");
    Serial.print("Current: "); Serial.print(current_mA); Serial.println(" mA");
  }

  Serial.println("----------------------------------------");
  delay(2000);
}
```

## 常见错误

- **未隔离共地跳线：** 一些通用紫色 INA3221 转接板在 PCB 走线上将 3 个通道的负极端子预先短接到系统地。若要用不同接地参考监测 3 个隔离电源，请切断 PCB 背面各通道之间的 GND 走线跳线。
- **忘记 `0x40` 的地址冲突：** `0x40` 也被 HDC1080、HTU21D 和 INA219 使用。将 `A0` 拉至 $V_{CC}$ 可将 INA3221 改为 `0x41`。

## 注意事项

- **INA3221 与 INA219 及 INA226 对比：** INA3221 监测 3 个通道，最高 26V；INA219 监测 1 个通道，最高 26V；INA226 监测 1 个通道，最高 36V，分辨率为 16 位。
