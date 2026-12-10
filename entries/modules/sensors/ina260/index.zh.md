## 概述

**INA260** 是 Texas Instruments 生产的 16 位精密数字电流、电压和功率监测器。与 INA219 或 INA226 等需要外部分立检测电阻的传统功率监测 IC 不同，INA260 在其 16 引脚 TSSOP 封装内部直接集成了一个 **出厂校准的 $2\ \text{m}\Omega$ 精密分流电阻**。

INA260 可在 **0 V 至 36 V** 的总线电压下测量高达 **$\pm 15\text{ A}$** 的连续双向电流（峰值电流可达 $\pm 36\text{ A}$），从而消除了走线电阻误差、元件选型计算和热校准漂移。它被广泛用于 Adafruit STEMMA QT 模块、机器人电机功率跟踪和 USB-C 供电监测。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 5.5 V DC |
| **总线电压范围（`VBUS`）** | 0 V 至 36 V DC |
| **连续电流额定值** | $\pm 15\text{ A}$ 连续（$\pm 36\text{ A}$ 峰值） |
| **集成分流电阻** | $2.0\ \text{m}\Omega \pm 0.1\%$ |
| **分辨率与 LSB** | 16 位 ADC（电流 $1.25\text{ mA/LSB}$，电压 $1.25\text{ mV/LSB}$，功率 $10\text{ mW/LSB}$） |
| **接口** | $I^2C$（快速模式最高 400 kHz，高速模式最高 3.4 MHz） |
| **默认 $I^2C$ 地址** | `0x40`（$A_0, A_1 \to \text{GND}$） |
| **工作电流** | 工作时 $310\ \mu\text{A}$ / 掉电 $2\ \mu\text{A}$ |

## 引脚分布与大电流接线端子

```pinout
module
```

转接板螺丝端子与 6 针逻辑排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 逻辑电源（+2.7 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `ALERT` | 数字输出 | 可编程报警 / 过流中断输出 |
| 6 | `VBUS` | 模拟输入 | 总线电压检测引脚（0 至 36V DC） |
| 螺丝 1 | `IN+` / `V+` | 大电流输入 | 电流正输入端子（连接电源 +） |
| 螺丝 2 | `IN-` / `V-` | 大电流输出| 电流负输出端子（连接负载 +） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.7 | 3.3 / 5.0 | 5.5 | V | DC |
| 总线电压范围 | $V_{BUS}$ | 0 | — | 36.0 | V | 与 $V_{CC}$ 无关 |
| 连续电流 | $I_{CONT}$ | -15.0 | — | +15.0 | A | $T_A \le 85^\circ\text{C}$ 连续 |
| 峰值电流 | $I_{PEAK}$ | -36.0 | — | +36.0 | A | $t_{pulse} < 1\text{ sec}$ |
| 分流电阻 | $R_{shunt}$| 1.998 | 2.0 | 2.002 | mΩ | 内部硅分流电阻 |
| 分流热漂移 | $TC_{shunt}$| — | 10 | — | ppm/°C | 低热漂移 |
| 总线电压精度 | $E_{bus}$ | -0.1% | $\pm 0.05\%$| +0.1%| — | 满量程 |
| 电流精度 | $E_{curr}$ | -0.5% | $\pm 0.15\%$| +0.5%| — | 满量程 |

## 直接读取的固定刻度（无需计算！）

由于 $2\ \text{m}\Omega$ 的内部分流电阻已在 IC 内出厂校准，因此无需计算任何自定义校准寄存器：

- **电流寄存器（`0x01`）：** 每 LSB 为 $1.25\text{ mA}$。

$$ \text{Current (A)} = \text{Raw Current Code} \times 0.00125 $$

- **总线电压寄存器（`0x02`）：** 每 LSB 为 $1.25\text{ mV}$。

$$ \text{Bus Voltage (V)} = \text{Raw Bus Voltage Code} \times 0.00125 $$

- **功率寄存器（`0x03`）：** 每 LSB 为 $10\text{ mW}$。

$$ \text{Power (W)} = \text{Raw Power Code} \times 0.010 $$

## 接线

| INA260 引脚 | → | Arduino / MCU | 负载 / 电源电路 | 备注 |
|---|---|---|---|---|
| 螺丝端子 `V+` | | — | 电源正极（+） | 大电流路径 |
| 螺丝端子 `V-` | | — | 负载正输入（+） | 大电流路径 |
| `VCC` | | 3.3V / 5V | — | 逻辑电源 |
| `GND` | | GND | 电源地（-） | 共享公共地 |
| `SCL` | | A5 / GPIO 22 | — | $I^2C$ 时钟 |
| `SDA` | | A4 / GPIO 21 | — | $I^2C$ 数据 |

## 示例（Adafruit_INA260 库）

```cpp
#include <Wire.h>
#include <Adafruit_INA260.h>

Adafruit_INA260 ina260 = Adafruit_INA260();

void setup() {
  Serial.begin(115200);
  while (!Serial) delay(10);

  Serial.println("Adafruit INA260 Test");

  if (!ina260.begin()) {
    Serial.println("Couldn't find INA260 chip! Check wiring.");
    while (1);
  }
  Serial.println("Found INA260 chip");
}

void loop() {
  Serial.print("Current: "); Serial.print(ina260.readCurrent()); Serial.println(" mA");
  Serial.print("Bus Voltage: "); Serial.print(ina260.readBusVoltage()); Serial.println(" mV");
  Serial.print("Power: "); Serial.print(ina260.readPower()); Serial.println(" mW");
  Serial.println();

  delay(1000);
}
```

## 常见错误

- **试图在不加散热的情况下测量 $>15\text{ A}$ 连续电流：** 超过 $15\text{ A}$ 的连续电流会在 16 引脚 TSSOP 封装内部产生显著的散热功率（$P = I^2 R = 15^2 \times 0.002 = 0.45\text{ W}$）。对于大电流负载，请确保使用厚铜 PCB 铺铜或外部散热。
- **`VBUS` 引脚悬空：** 如果 `VBUS` 未连接，电压和功率寄存器将读取为 0。请将 `VBUS` 连接到 `V+` 以监测总线电压。

## 注意事项

- **INA260 与 INA226 对比：** INA260 集成了 $2\ \text{m}\Omega$、$15\text{ A}$ 的分流电阻；INA226 则需要外部分立分流电阻。
