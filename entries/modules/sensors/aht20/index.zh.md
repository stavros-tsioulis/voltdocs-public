## 概述

**AHT20**（及其前代 AHT10）是 ASAIR（奥松电子）制造的数字 MEMS 温湿度传感器。它配备定制的 ASIC 信号处理芯片、电容式 MEMS 湿敏元件和片上温度传感器，可通过 $I^2C$ 总线输出出厂校准的数字测量值。

AHT20 精度更高（温度 $\pm 0.3^\circ\text{C}$，相对湿度 $\pm 2\%\text{ RH}$）、功耗更低，采用标准 SMD 封装且价格低廉，已成为室内空气质量监测器、智能温控器和 ESPHome 气象站中替代 DHT11、DHT22 等老式传感器的热门选择。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.0 V 至 5.5 V DC |
| **接口** | $I^2C$（标准模式 100 kHz / 快速模式 400 kHz） |
| **$I^2C$ 地址** | `0x38`（固定） |
| **温度范围** | $-40^\circ\text{C}$ 至 $+85^\circ\text{C}$（典型 $\pm 0.3^\circ\text{C}$） |
| **湿度范围** | $0\%$ 至 $100\%\text{ RH}$（典型 $\pm 2\%\text{ RH}$） |
| **测量电流** | 活动 $0.98\text{ mA}$ / 待机 $0.25\ \mu\text{A}$ |
| **响应时间** | $t_63\% \le 8\text{ s}$ |

## 引脚分布

```pinout
module
```

转接模块使用标准 4 引脚 0.1"（2.54 mm）排针或 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电电压（+2.0 V 至 +5.5 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟（需要上拉电阻） |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据（需要上拉电阻） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.0 | 3.3 / 5.0 | 5.5 | V | DC |
| 电源电流（测量中） | $I_{CC}$ | — | 0.98 | 1.5 | mA | 转换期间 $V_{CC} = 3.3\text{ V}$ |
| 电源电流（待机） | $I_{sb}$ | — | 0.25 | 1.0 | µA | 睡眠状态 |
| 温度分辨率 | $T_{res}$ | — | 0.01 | — | °C | 20 位输出 |
| 温度精度 | $T_{acc}$ | -0.3 | $\pm 0.3$ | +0.3 | °C | $0^\circ\text{C}$ 至 $55^\circ\text{C}$ |
| 相对湿度分辨率 | $RH_{res}$ | — | 0.024 | — | % RH | 20 位输出 |
| 相对湿度精度 | $RH_{acc}$ | -2.0 | $\pm 2.0$ | +2.0 | % RH | $25^\circ\text{C}$ 时，10%–90% RH |
| $I^2C$ 时钟频率 | $f_{SCL}$ | 0 | 100 | 400 | kHz | 标准 / 快速模式 |

## $I^2C$ 通信与协议

AHT20 使用固定的 7 位 $I^2C$ 地址 **`0x38`**。

1. **初始化：** 上电（$V_{CC} > 2.0\text{V}$）后等待 40 ms。读取状态字节。若位 3（`0x08`）为 0，则发送初始化命令 `0xBE 0x08 0x00` 并等待 10 ms。
2. **触发测量：** 发送 3 字节命令序列 `0xAC 0x33 0x00`。
3. **读取数据：** 等待 80 ms 让测量完成。从 `0x38` 读取 7 个字节：
   - 字节 0：状态字节（位 7 = 忙标志：0 就绪，1 测量中）。
   - 字节 1–3：20 位原始湿度数据（$S_{RH}$）。
   - 字节 3–5：20 位原始温度数据（$S_{T}$）。
   - 字节 6：CRC-8 校验和。

### 换算公式

$$ \text{Relative Humidity (\% RH)} = \left( \frac{S_{RH}}{2^{20}} \right) \times 100\% $$

$$ \text{Temperature } (^\circ\text{C}) = \left( \frac{S_{T}}{2^{20}} \right) \times 200 - 50 $$

## 接线

| 传感器引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 宽压 2.0V–5.5V 供电范围 |
| `GND` | | GND | GND | 共地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟（建议 $4.7\text{ k}\Omega$ 上拉） |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据（建议 $4.7\text{ k}\Omega$ 上拉） |

## 示例

```cpp
#include <Wire.h>
#include <Adafruit_AHTX0.h>

Adafruit_AHTX0 aht;

void setup() {
  Serial.begin(9600);
  while (!Serial) delay(10);

  Serial.println("Initializing AHT20 Sensor...");
  if (!aht.begin()) {
    Serial.println("Could not find AHT20 sensor! Check wiring.");
    while (1) delay(10);
  }
  Serial.println("AHT20 initialized successfully.");
}

void loop() {
  sensors_event_t humidity, temp;
  aht.getEvent(&humidity, &temp);

  Serial.print("Temperature: ");
  Serial.print(temp.temperature);
  Serial.print(" °C | Humidity: ");
  Serial.print(humidity.relative_humidity);
  Serial.println(" %RH");

  delay(2000);
}
```

## 常见错误

- **触发测量后没有等待 80 ms：** 在忙位（状态位 7）降为 0 之前读取字节，会得到过期或全零的 20 位传感器数据。
- **混淆 AHT10 与 AHT20 的初始化命令：** AHT10 使用 `0xE1 0x08 0x00`，而 AHT20 需要 `0xBE 0x08 0x00`。现代库会自动识别并发送正确的字节序列。
- **MEMS 元件上结露：** 接触水滴会暂时改变电容读数。请把传感器放在干燥的环境空气中 24 小时以恢复。

## 备注

- **AHT20 与 SHT31 对比：** AHT20 的精度与 Sensirion 的 SHT30/SHT31 相当，但单价更低，非常适合大批量 IoT 节点。
