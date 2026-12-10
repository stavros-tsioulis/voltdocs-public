## 概述

**PCF8591** 是 NXP Semiconductors 制造的单芯片 8 位 CMOS 数据采集 IC。它集成四个单端（或两个差分）8 位模拟输入、一路 8 位数模转换器（DAC）输出、内部跟踪保持电路和标准 $I^2C$ 总线接口。

标准蓝色 PCB 扩展模块将 PCF8591 与三个板载模拟元件配套：NTC 热敏电阻、光敏电阻（LDR）和微调电位器，通过可拆跳线连接到 `AIN0`–`AIN2`。它广泛用于 Raspberry Pi 和 Arduino 入门项目，学习通过 $I^2C$ 进行模数和数模转换。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.5 V 至 6.0 V DC |
| **ADC 分辨率** | 8 位（256 个离散电平） |
| **ADC 通道** | 4 个单端、2 个差分或混合 |
| **DAC 分辨率** | 8 位（一路模拟电压输出引脚 `AOUT`） |
| **接口** | $I^2C$（标准 100 kHz） |
| **默认 $I^2C$ 地址** | `0x48`（3 个硬件地址引脚 $A_0, A_1, A_2 \to \text{GND}$） |
| **工作电流** | 活动 $250\ \mu\text{A}$ / 待机 $10\ \mu\text{A}$ |

## 引脚图

```pinout
module
```

常见 4 引脚 $I^2C$ + 4 引脚模拟扩展排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源电压（+2.5 V 至 +6.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 4 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 5 | `AIN0` | 模拟输入 | 模拟通道 0（模块跳线 P5 连接到 LDR） |
| 6 | `AIN1` | 模拟输入 | 模拟通道 1（跳线 P4 连接到热敏电阻） |
| 7 | `AIN2` | 模拟输入 | 模拟通道 2（跳线 P6 连接到电位器） |
| 8 | `AIN3` | 模拟输入 | 模拟通道 3（空闲外部模拟输入） |
| 9 | `AOUT` | 模拟输出 | 8 位 DAC 输出电压引脚 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.5 | 3.3 / 5.0 | 6.0 | V | DC |
| 参考电压 | $V_{AGND} \dots V_{REF}$ | $V_{SS}$ | — | $V_{DD}$ | V | 模拟参考范围 |
| ADC 转换时间 | $t_{conv}$ | — | 90 | — | µs | 受 $I^2C$ 时钟速度限制 |
| ADC 非线性 | $E_L$ | -1 | $\pm 0.5$ | +1 | LSB | 8 位分辨率 |
| DAC 压摆率 | $SR_{dac}$ | — | 100 | — | V/ms | 满量程阶跃输出 |
| DAC 负载电阻 | $R_L$ | 10 | — | — | kΩ | 连接到 `AOUT` |

## 控制字节与协议

PCF8591 在 $I^2C$ 器件地址（`0x48`）之后立即发送单个控制字节：

- **位 7：** 始终为 0。
- **位 6：** `ANALOG OUTPUT ENABLE`（1 = 使能 DAC `AOUT` 输出，0 = 高阻）。
- **位 5–4：** 模拟输入编程模式（`00` = 4 个单端输入）。
- **位 3：** 始终为 0。
- **位 2：** 自动递增标志（1 = 顺序读取时自动在 `AIN0`–`AIN3` 间循环）。
- **位 1–0：** 通道选择（`00` = AIN0，`01` = AIN1，`10` = AIN2，`11` = AIN3）。

$$ V_{AIN} = \frac{\text{Byte Value}}{255} \times V_{CC} $$

$$ V_{AOUT} = \frac{\text{DAC Write Byte}}{255} \times V_{CC} $$

## 接线

| PCF8591 引脚 | → | Arduino / Raspberry Pi | 说明 |
|---|---|---|---|
| `VCC` | | 5V / 3.3V | 与主机 MCU 逻辑电平匹配 |
| `GND` | | GND | 系统地 |
| `SDA` | | A4 / GPIO 2（SDA） | $I^2C$ 数据 |
| `SCL` | | A5 / GPIO 3（SCL） | $I^2C$ 时钟 |

## 示例

```cpp
#include <Wire.h>

#define PCF8591_ADDRESS 0x48

void setup() {
  Serial.begin(9600);
  Wire.begin();
}

void loop() {
  // 使能 DAC 输出并读取 AIN0（通道 0）
  Wire.beginTransmission(PCF8591_ADDRESS);
  Wire.write(0x40); // 0x40 = 使能 DAC（位 6），读取 AIN0
  Wire.write(128);  // 将 DAC AOUT 设为中点（约 2.5V）
  Wire.endTransmission();

  Wire.requestFrom(PCF8591_ADDRESS, 2);
  Wire.read(); // 返回的第一个字节是上一次转换结果；丢弃
  uint8_t adcValue = Wire.read();

  float voltage = (adcValue / 255.0) * 5.0;
  Serial.print("AIN0 ADC: "); Serial.print(adcValue);
  Serial.print(" | Voltage: "); Serial.print(voltage); Serial.println(" V");

  delay(500);
}
```

## 常见错误

- **丢弃第一个 I²C 读取字节：** PCF8591 使用流水线转换架构。通过 $I^2C$ 读取通道时，返回的第一个字节是**上一次**通道采样。请始终丢弃第一个字节或执行两次连续读取。
- **外部信号忘记拆除跳线：** 在标准蓝色模块上，跳线 P4、P5、P6 将 `AIN0`–`AIN2` 硬接到板载传感器。要在 `AIN0`–`AIN2` 上读取外部模拟电压，请移除对应的短接跳线。

## 注释

- **PCF8591 与 ADS1115：** PCF8591 为 8 位（256 步）并带 DAC 输出；ADS1115 为 16 位（65,536 步）精密 ADC，无 DAC。
