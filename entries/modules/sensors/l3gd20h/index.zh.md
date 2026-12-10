## 概述

**L3GD20H** 是 STMicroelectronics 生产的三轴数字角速率传感器（陀螺仪）。它测量绕 X、Y、Z 轴的旋转角速度，用户可选量程为 $\pm 245\text{ dps}$、$\pm 500\text{ dps}$ 和 $\pm 2000\text{ dps}$（度每秒）。

L3GD20H 采用紧凑的 16 引脚 $3 \times 3\text{ mm}$ LGA 封装，内置 16 位 ADC、可配置的低通和高通数字滤波器、32 级 FIFO 缓冲器、嵌入式温度传感器和双可编程中断发生器。它用于航位推算导航、光学图像稳定、RC 四轴飞行器飞行稳定和游戏体感控制器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带板载稳压器的转接板） |
| **芯片供电电压（`VDD`）** | 2.2 V 至 3.6 V DC（标称 3.0 V） |
| **接口** | $I^2C$（最高 400 kHz）和 3 线 / 4 线 SPI（最高 10 MHz） |
| **默认 $I^2C$ 地址** | `0x6B`（`SDO`/`SA0` 引脚接高至 3.3V） |
| **备用 $I^2C$ 地址** | `0x6A`（`SDO`/`SA0` 引脚接低至 GND） |
| **满量程角速率** | $\pm 245\text{ dps}, \pm 500\text{ dps}, \pm 2000\text{ dps}$ |
| **输出分辨率** | 16 位二进制补码（$I^2C$/SPI） |
| **工作电流** | 工作时 6.0 mA / 掉电 $5.0\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

转接模块提供 8 针或 9 针 0.1"（2.54 mm）排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` / `SPC` | 数字输入 | $I^2C$ 时钟 / SPI 时钟 |
| 4 | `SDA` / `SDI` | 数字输入 / 输出 | $I^2C$ 数据 / SPI 串行数据输入 |
| 5 | `SDO` / `SA0` | 数字输出 | SPI 数据输出 / $I^2C$ 地址位 0（高 = `0x6B`，低 = `0x6A`） |
| 6 | `CS` | 数字输入 | SPI 片选（高 = $I^2C$ 模式，低 = SPI 模式） |
| 7 | `INT1` | 数字输出 | 可编程中断线 1（数据就绪 / 阈值触发） |
| 8 | `INT2` / `DRDY` | 数字输出 | 中断线 2 / 数据就绪信号 |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 工作供电电流 | $I_{CC}$ | — | 6.0 | 8.0 | mA | 正常工作状态 |
| 掉电电流 | $I_{pd}$ | — | 5.0 | 10.0 | µA | 软件掉电 |
| 灵敏度（$\pm 245\text{ dps}$）| $So_{245}$ | 7.6 | 8.75 | 9.8 | mdps/digit | 16 位输出 |
| 灵敏度（$\pm 500\text{ dps}$）| $So_{500}$ | 15.3 | 17.50 | 19.7 | mdps/digit | 16 位输出 |
| 灵敏度（$\pm 2000\text{ dps}$）| $So_{2000}$ | 61.25 | 70.00 | 78.75 | mdps/digit | 16 位输出 |
| 输出数据速率 | $f_{ODR}$ | 12.5 | 100 | 800 | Hz | 通过 `CTRL1` 配置 |

## 寄存器映射

| 地址 | 寄存器 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| `0x0F` | `WHO_AM_I` | 读 | `0xD7` | 器件识别寄存器（L3GD20H 始终返回 `0xD7`） |
| `0x20` | `CTRL1` | 读/写 | `0x07` | 数据速率（$ODR$）、带宽截止频率、功耗模式、X/Y/Z 使能 |
| `0x23` | `CTRL4` | 读/写 | `0x00` | 满量程选择（$\pm 245 / \pm 500 / \pm 2000\text{ dps}$）、SPI 模式 |
| `0x26` | `OUT_TEMP` | 读 | — | 内部温度传感器输出字节 |
| `0x28`–`0x29` | `OUT_X_L` / `H` | 读 | — | X 轴角速率输出字节 |
| `0x2A`–`0x2B` | `OUT_Y_L` / `H` | 读 | — | Y 轴角速率输出字节 |
| `0x2C`–`0x2D` | `OUT_Z_L` / `H` | 读 | — | Z 轴角速率输出字节 |

## 接线

| L3GD20H 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 3.3V 稳压器 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CS`  | | 3.3V / 5V | 3.3V | **$I^2C$ 模式下需拉高** |
| `SDO` | | 3.3V / 5V | 3.3V | 接 VCC 为 `0x6B`，接 GND 为 `0x6A` |

## 示例

```cpp
#include <Wire.h>
#include <Adafruit_L3GD20_U.h>

Adafruit_L3GD20_Unified gyro = Adafruit_L3GD20_Unified(20);

void setup() {
  Serial.begin(115200);
  Serial.println("L3GD20H Gyroscope Test");

  /* Enable auto-ranging */
  gyro.enableAutoRange(true);

  /* Initialize the sensor */
  if (!gyro.begin()) {
    Serial.println("Could not find L3GD20H! Check wiring.");
    while (1);
  }
  Serial.println("L3GD20H initialized.");
}

void loop() {
  sensors_event_t event;
  gyro.getEvent(&event);

  Serial.print("X: "); Serial.print(event.gyro.x); Serial.print(" rad/s  ");
  Serial.print("Y: "); Serial.print(event.gyro.y); Serial.print(" rad/s  ");
  Serial.print("Z: "); Serial.print(event.gyro.z); Serial.println(" rad/s");

  delay(200);
}
```

## 常见错误

- **在 $I^2C$ 设置中让 `CS` 悬空：** 与 ST 加速度计一样，`CS` 未连接时噪声会切换到 SPI 模式。**$I^2C$ 模式下请将 `CS` 拉高至 $V_{CC}$。**
- **假设零速率输出为 0 dps：** 所有机械 MEMS 陀螺仪都存在静态零速率偏移漂移。应用代码必须在启动时静止状态下进行 500 次采样校准，以减去 X、Y、Z 轴的直流偏置。
- **`WHO_AM_I` 寄存器不匹配：** 较旧的 L3GD20 芯片返回 `0xD4`，而较新的 L3GD20H 芯片返回 `0xD7`。请确保所用库支持 `0xD7`。

## 注意事项

- **L3GD20 与 L3GD20H 对比：** L3GD20H 降低了功耗，增加了 32 级 FIFO 缓冲器，改善了零速率偏移稳定性，并将满量程从 $\pm 250\text{ dps}$ 改为 $\pm 245\text{ dps}$。
