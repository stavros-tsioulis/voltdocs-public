## 概述

**BMI160** 是 Bosch Sensortec 制造的超低功耗 16 位六轴惯性测量单元（IMU）。它采用微型 $2.5 \times 3.0\text{ mm}$ 14 引脚 LGA 封装，集成了三轴加速度计（$\pm 2g \dots \pm 16g$）和三轴角速率陀螺仪（$\pm 125 \dots \pm 2000\text{ dps}$）。

BMI160 面向移动设备、可穿戴设备和电池供电的 IoT 节点设计，全速工作电流仅 **$950\ \mu\text{A}$**（加速度计和陀螺仪同时开启）。它内置 1024 字节硬件 FIFO 缓冲、自主计步器以及硬件手势识别（任意运动、双击、方向检测）。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 的转接板） |
| **IC 供电电压（`VDD`）** | 1.71 V 至 3.6 V DC（标称 1.8 V 或 3.3 V） |
| **接口** | $I^2C$（最高 1.0 MHz）与 3 线 / 4 线 SPI（最高 10 MHz） |
| **默认 $I^2C$ 地址** | `0x68`（`SDO` 引脚接 GND 为低） |
| **备用 $I^2C$ 地址** | `0x69`（`SDO` 引脚接 3.3V 为高） |
| **加速度量程** | $\pm 2g, \pm 4g, \pm 8g, \pm 16g$ |
| **陀螺量程** | $\pm 125\text{ dps}, \pm 250\text{ dps}, \pm 500\text{ dps}, \pm 1000\text{ dps}, \pm 2000\text{ dps}$ |
| **工作电流** | 活动 $950\ \mu\text{A}$（加速度 + 陀螺）/ 挂起 $3\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

标准 7 引脚或 8 引脚 0.1"（2.54 mm）转接模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `SCL` / `SCK` | 数字输入 | $I^2C$ 串行时钟 / SPI 时钟 |
| 4 | `SDA` / `SDI` | 数字输入 / 输出 | $I^2C$ 串行数据 / SPI 串行数据输入 |
| 5 | `SDO` / `ADDR`| 数字输出 | SPI 数据输出 / $I^2C$ 地址选择（低 = `0x68`，高 = `0x69`） |
| 6 | `CS` | 数字输入 | SPI 片选（高电平 = $I^2C$ 模式，低电平 = SPI 模式） |
| 7 | `INT1` | 数字输出 | 中断线 1（运动 / 敲击 / 计步中断） |
| 8 | `INT2` | 数字输出 | 中断线 2（数据就绪 / FIFO 水位） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 工作电源电流 | $I_{CC}$ | — | 950 | 1200 | µA | 加速度 + 陀螺工作 |
| 低功耗加速度电流 | $I_{acc\_lp}$| — | 18 | 30 | µA | 10 Hz 采样率 |
| 加速度灵敏度（$\pm 2g$） | $S_{acc}$ | — | 16384 | — | LSB/g | 16 位二进制补码 |
| 陀螺灵敏度（$\pm 250\text{ dps}$）| $S_{gyro}$ | — | 131.2 | — | LSB/dps | 16 位二进制补码 |
| FIFO 缓冲区大小 | $FIFO$ | — | 1024 | — | 字节 | 可配置帧存储 |

## $I^2C$ 寄存器访问与计算

| 地址 | 寄存器 | 访问 | 说明 |
|---|---|---|---|
| `0x00` | `CHIP_ID` | 读 | 返回 `0xD1`（BMI160 的芯片 ID） |
| `0x0C`–`0x11` | `GYR_X/Y/Z` | 读 | 16 位有符号陀螺仪数据 |
| `0x12`–`0x17` | `ACC_X/Y/Z` | 读 | 16 位有符号加速度计数据 |
| `0x7E` | `CMD` | 写 | 命令寄存器（`0x11` = 加速度正常模式，`0x15` = 陀螺正常模式） |

$$ \text{Accel (g)} = \frac{\text{Raw 16-bit Signed Value}}{16384} \quad (\text{at } \pm 2g \text{ range}) $$

$$ \text{Gyro (dps)} = \frac{\text{Raw 16-bit Signed Value}}{131.2} \quad (\text{at } \pm 250\text{ dps} \text{ range}) $$

## 接线

| BMI160 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CS`  | | 3.3V / 5V | 3.3V | **拉高以进入 $I^2C$ 模式** |

## 示例（Arduino BMI160 库）

```cpp
#include <Wire.h>
#include <BMI160Gen.h>

const int i2c_addr = 0x68;

void setup() {
  Serial.begin(115200);
  while (!Serial);

  Serial.println("Initializing BMI160 IMU...");
  BMI160.begin(BMI160Gen::I2C_MODE, i2c_addr);

  // 设置量程
  BMI160.setGyroRange(250);   // +/- 250 dps
  BMI160.setAccelerometerRange(2); // +/- 2g

  Serial.println("BMI160 initialized.");
}

void loop() {
  int gx, gy, gz;
  int ax, ay, az;

  // 读取原始 16 位传感器数据
  BMI160.readMotionSensor(ax, ay, az, gx, gy, gz);

  float accelX = ax / 16384.0;
  float gyroX  = gx / 131.2;

  Serial.print("Accel X: "); Serial.print(accelX); Serial.print(" g\t");
  Serial.print("Gyro X: "); Serial.print(gyroX); Serial.println(" dps");

  delay(200);
}
```

## 常见错误

- **在 $I^2C$ 模式下让 `CS` 悬空：** 把 `CS` 接到 3.3V 高电平，防止随机回落到 SPI 模式。
- **忘记上电命令序列（`0x7E`）：** 与 MPU6050 不同，BMI160 上电后处于挂起模式。主机 MCU 必须向寄存器 `0x7E` 写入命令 `0x11`（加速度正常模式）和 `0x15`（陀螺正常模式）才能激活传感器。

## 备注

- **BMI160 与 MPU6050 对比：** BMI160 功耗 $<1\text{ mA}$（MPU6050 为 $3.8\text{ mA}$），带 1024 字节硬件 FIFO，并集成了硬件计步器。
