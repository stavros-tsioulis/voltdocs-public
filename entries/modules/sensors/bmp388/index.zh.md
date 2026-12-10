## 概述

**BMP388** 是 Bosch Sensortec 制造的 24 位高精度数字气压与温度传感器。它是 BMP280 的高性能继任者，采用超小 $2.0 \times 2.0\text{ mm}$ 10 引脚 LGA 封装，带 512 字节 FIFO 缓冲和先进的 MEMS 压阻式压力敏感元件。

BMP388 具有出色的 **$\pm 0.5\text{ meters}$**（$\pm 8\text{ Pa}$）相对高度精度，压力噪声低至 $0.08\text{ Pa}$ RMS，是无人机飞控（定高模式）、室内楼层导航、垂直速度估计和精密气象站的首选高度计传感器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 的转接板） |
| **IC 供电电压（`VDD`）** | 1.65 V 至 3.6 V DC（标称 1.8 V 或 3.3 V） |
| **接口** | $I^2C$（最高 3.4 MHz）与 3 线 / 4 线 SPI（最高 10 MHz） |
| **默认 $I^2C$ 地址** | `0x77`（`SDO` 引脚接 3.3V 为高） |
| **备用 $I^2C$ 地址** | `0x76`（`SDO` 引脚接 GND 为低） |
| **压力范围** | 300 hPa 至 1250 hPa（$30\text{ kPa to }125\text{ kPa}$） |
| **压力 RMS 噪声** | $0.08\text{ Pa}$（在超高分辨率与 IIR 滤波下） |
| **相对高度精度** | $\pm 0.5\text{ m}$（相当于 $\pm 8\text{ Pa}$） |
| **工作电源电流** | 1 Hz 采样时 $3.4\ \mu\text{A}$ / 待机 $2\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

转接模块提供 6 引脚 0.1"（2.54 mm）排针或 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` / `SCK` | 数字输入 | $I^2C$ 串行时钟 / SPI 时钟 |
| 4 | `SDA` / `SDI` | 数字输入 / 输出 | $I^2C$ 串行数据 / SPI 串行数据输入 |
| 5 | `SDO` / `ADR` | 数字输出 | SPI 数据输出 / $I^2C$ 地址选择（低 = `0x76`，高 = `0x77`） |
| 6 | `CS` | 数字输入 | SPI 片选（高电平 = $I^2C$ 模式，低电平 = SPI 模式） |
| 7 | `INT` | 数字输出 | 可编程中断输出线（FIFO 水位 / 数据就绪） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 工作电源电流 | $I_{CC}$ | — | 3.4 | 700 | µA | 1 Hz 强制模式 vs 最大过采样 |
| 深度睡眠电流 | $I_{sleep}$ | — | 2.0 | 5.0 | µA | 睡眠模式 |
| 压力测量范围| $P_{range}$ | 300 | — | 1250 | hPa | 海平面下 $9000\text{m}$ 至海平面上 $9000\text{m}$ |
| 绝对压力精度| $P_{abs\_acc}$| -50 | $\pm 50$ | +50 | Pa | $300\dots 1100\text{ hPa}, 0\dots 65^\circ\text{C}$ |
| 相对压力精度| $P_{rel\_acc}$| -8 | $\pm 8$ | +8 | Pa | $25^\circ\text{C}, 700\dots 1100\text{ hPa}$（$\pm 0.5\text{m}$） |
| 温度精度（BMP388） | $T_{acc}$ | -0.5 | $\pm 0.5$ | +0.5 | °C | $0^\circ\text{C} \le T \le 65^\circ\text{C}$ |
| 最大输出数据率 | $f_{ODR}$ | 0.001 | — | 200 | Hz | 可配置采样率 |

## 压高公式（气压换算海拔）

根据测得的气压 $P$（单位 hPa）计算海拔 $h$（单位米）：

$$ h = \frac{T_0}{L} \times \left[ 1 - \left( \frac{P}{P_0} \right)^{\frac{R \cdot L}{g \cdot M}} \right] \approx 44330 \times \left[ 1 - \left( \frac{P}{1013.25} \right)^{0.1903} \right] $$

- $P$：测得的气压，单位 hPa。
- $P_0$：海平面参考气压（标称 $1013.25\text{ hPa}$，或当地机场当前的 QNH 修正气压）。

## 接线

| BMP388 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CS`  | | 3.3V / 5V | 3.3V | **拉高以进入 $I^2C$ 模式** |

## 示例

```cpp
#include <Wire.h>
#include <SPI.h>
#include <Adafruit_BMP388.h>

#define SEALEVELPRESSURE_HPA (1013.25)

Adafruit_BMP388 bmp;

void setup() {
  Serial.begin(115200);
  while (!Serial) delay(10);

  Serial.println("BMP388 test");

  if (!bmp.begin_I2C(0x77)) { // 默认地址 0x77
    Serial.println("Could not find BMP388 sensor! Check CS and SDO pins.");
    while (1);
  }

  // 设置过采样并初始化滤波器
  bmp.setTemperatureOversampling(BMP3_OVERSAMPLING_8X);
  bmp.setPressureOversampling(BMP3_OVERSAMPLING_32X);
  bmp.setIIRFilterCoeff(BMP3_IIR_FILTER_COEFF_3);
  bmp.setOutputDataRate(BMP3_ODR_50_HZ);
}

void loop() {
  if (!bmp.performReading()) {
    Serial.println("Failed to perform reading");
    return;
  }

  Serial.print("Temperature = "); Serial.print(bmp.temperature); Serial.println(" *C");
  Serial.print("Pressure = "); Serial.print(bmp.pressure / 100.0); Serial.println(" hPa");
  Serial.print("Approx Altitude = "); Serial.print(bmp.readAltitude(SEALEVELPRESSURE_HPA)); Serial.println(" m");

  delay(200);
}
```

## 常见错误

- **在 $I^2C$ 模式下让 `CS` 悬空：** 若 `CS` 未连接，电噪声会使 IC 掉入 SPI 模式。**进行 $I^2C$ 通信时请把 `CS` 接到 3.3V 高电平。**
- **让传感器开孔暴露在直射阳光或气流中：** 无人机螺旋桨产生的气流或环境阳光热辐射会造成高达 $\pm 20\text{ Pa}$（$\pm 1.5\text{ m}$）的气压波动误差。在无人机上请用开孔深色泡棉覆盖传感器。

## 备注

- **BMP280 与 BMP388 对比：** BMP388 把相对高度精度从 $\pm 1.0\text{ m}$ 提升到 $\pm 0.5\text{ m}$，并显著降低了压力噪声。
