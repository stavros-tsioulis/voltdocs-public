## 概述

**LSM9DS1** 是 STMicroelectronics 制造的 9 自由度（9-DoF）系统级封装（SiP）运动传感器。它将 3 轴数字加速度计、3 轴数字陀螺仪和 3 轴数字磁力计集成在一个 $3.5 \times 3.0\text{ mm}$ 封装中。

LSM9DS1 通过 $I^2C$ 或 SPI 输出 16 位分辨率数据，配合传感器融合算法（如 Madgwick 或 Mahony 滤波器）可实现完整的 3D 姿态追踪（航向、俯仰和横滚）。它是机器人导航、无人机 AHRS 飞控、虚拟现实控制器以及航天/卫星载荷追踪中的标准配置。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 LDO 的扩展板模块） |
| **IC 电源电压（`VDD`）** | 1.9 V 至 3.6 V DC |
| **接口** | $I^2C$（最高 400 kHz）与 3 线 / 4 线 SPI（最高 10 MHz） |
| **$I^2C$ 地址（加速度/陀螺仪）**| `0x6B`（默认；备选 `0x6A`） |
| **$I^2C$ 地址（磁力计）**| `0x1E`（默认；备选 `0x1C`） |
| **加速度量程** | $\pm 2g, \pm 4g, \pm 8g, \pm 16g$ |
| **陀螺仪量程** | $\pm 245\text{ dps}, \pm 500\text{ dps}, \pm 2000\text{ dps}$ |
| **磁力计量程** | $\pm 4\text{ Gauss}, \pm 8\text{ Gauss}, \pm 12\text{ Gauss}, \pm 16\text{ Gauss}$ |
| **电流消耗** | 活动 4.6 mA（全部 9 轴使能）/ 掉电 $4\ \mu\text{A}$ |

## 引脚图

```pinout
module
```

扩展板模块提供 10 引脚或 12 引脚 0.1"（2.54 mm）排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` / `SPC` | 数字输入 | $I^2C$ 时钟 / SPI 时钟 |
| 4 | `SDA` / `SDI` | 数字输入 / 输出 | $I^2C$ 数据 / SPI 串行数据输入 |
| 5 | `CSAG` | 数字输入 | 加速度/陀螺仪片选（高 = $I^2C$ 模式） |
| 6 | `CSM` | 数字输入 | 磁力计片选（高 = $I^2C$ 模式） |
| 7 | `SDOAG` | 数字输出 | 加速度/陀螺仪的 $I^2C$ 地址位（低 = `0x6A`，高 = `0x6B`） |
| 8 | `SDOM` | 数字输出 | 磁力计的 $I^2C$ 地址位（低 = `0x1C`，高 = `0x1E`） |
| 9 | `INT1` | 数字输出 | 中断 1 线（加速度/陀螺仪） |
| 10 | `INT_M` | 数字输出 | 中断线（磁力计） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 4.6 | 6.0 | mA | 加速度 + 陀螺仪 + 磁力计活动 |
| 加速度灵敏度（$\pm 2g$） | $S_{acc}$ | — | 0.061 | — | mg/LSB | 16 位输出 |
| 陀螺仪灵敏度（$\pm 245\text{ dps}$）| $S_{gyro}$ | — | 8.75 | — | mdps/LSB | 16 位输出 |
| 磁力计灵敏度（$\pm 4\text{ Gauss}$） | $S_{mag}$ | — | 0.14 | — | mGauss/LSB | 16 位输出 |
| 最大加速度 ODR | $f_{ODR\_acc}$ | 14.9 | — | 952 | Hz | 可配置 |
| 最大陀螺仪 ODR | $f_{ODR\_gyro}$| 14.9 | — | 952 | Hz | 可配置 |
| 最大磁力计 ODR | $f_{ODR\_mag}$ | 0.625| — | 80 | Hz | 可配置 |

## 单个封装中的双 $I^2C$ 设备

LSM9DS1 在同一硅片封装内包含**两个独立的 $I^2C$ 子设备**：
1. **加速度计与陀螺仪引擎：** 默认 $I^2C$ 地址 **`0x6B`**（`WHO_AM_I` 寄存器 `0x0F` 返回 `0x68`）。
2. **磁力计引擎：** 默认 $I^2C$ 地址 **`0x1E`**（`WHO_AM_I_M` 寄存器 `0x0F` 返回 `0x3D`）。

## 接线

| LSM9DS1 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块包含 3.3V 稳压器 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CSAG`| | 3.3V / 5V | 3.3V | **$I^2C$ 模式下必须拉高** |
| `CSM` | | 3.3V / 5V | 3.3V | **$I^2C$ 模式下必须拉高** |

## 示例

```cpp
#include <Wire.h>
#include <SPI.h>
#include <Adafruit_LSM9DS1.h>

Adafruit_LSM9DS1 lsm = Adafruit_LSM9DS1();

void setup() {
  Serial.begin(115200);
  Serial.println("LSM9DS1 9-DOF test");

  // 初始化 I2C 模式
  if (!lsm.begin()) {
    Serial.println("Could not find LSM9DS1! Check CSAG and CSM pins.");
    while (1);
  }
  Serial.println("LSM9DS1 initialized successfully.");
  
  lsm.setupAccel(lsm.LSM9DS1_ACCELRANGE_2G);
  lsm.setupMag(lsm.LSM9DS1_MAGGAIN_4GAUSS);
  lsm.setupGyro(lsm.LSM9DS1_GYROSCALE_245DPS);
}

void loop() {
  lsm.read();
  
  sensors_event_t a, m, g, temp;
  lsm.getEvent(&a, &m, &g, &temp);

  Serial.print("Accel X: "); Serial.print(a.acceleration.x); Serial.print(" m/s^2\t");
  Serial.print("Gyro X: "); Serial.print(g.gyro.x); Serial.print(" rad/s\t");
  Serial.print("Mag X: "); Serial.print(m.magnetic.x); Serial.println(" uT");

  delay(200);
}
```

## 常见错误

- **让 `CSAG` 或 `CSM` 悬空：** 任一芯片选择引脚未连接，都会使对应的子设备进入 SPI 模式，导致地址 `0x6B` 或 `0x1E` 在 $I^2C$ 上无响应。
- **未进行磁力计硬铁校准：** 附近的金属、电池引线或 PCB 地平面会引起静态磁偏移。软件校准必须计算偏移向量（$V_x, V_y, V_z$），以使磁力计读数居中。

## 备注

- **LSM9DS1 与 MPU9250 对比：** LSM9DS1 是 STMicroelectronics 对 InvenSense MPU9250 9-DoF IMU 的主要竞争产品。
