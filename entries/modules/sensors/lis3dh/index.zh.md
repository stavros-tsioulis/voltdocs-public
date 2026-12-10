## 概述

**LIS3DH** 是 STMicroelectronics MEMS 传感器 "nano" 系列中的一款超低功耗 3 轴高性能线性加速度计。它采用紧凑的 $3 \times 3 \times 1\text{ mm}$ 16 引脚 LGA 封装，集成了 3 轴电容式敏感元件以及通过 $I^2C$ 或 SPI 输出 16 位数字加速度数据的 IC 接口。

在低功耗工作模式下仅消耗 $2\ \mu\text{A}$（正常模式下为 $11\ \mu\text{A}$），LIS3DH 具备可编程满量程（$\pm 2g$、$\pm 4g$、$\pm 8g$、$\pm 16g$）、32 级 FIFO 缓冲区、两个独立的可编程中断引脚、集成温度传感器，以及用于单击/双击（敲击）检测和自由落体感应的专用硬件逻辑。它广泛用于电池供电的可穿戴设备、资产追踪器、倾角传感器和敲击唤醒 UI 设备。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（板载 LDO 的扩展板） |
| **IC 电源电压（`VDD`）** | 1.71 V 至 3.6 V DC |
| **接口** | $I^2C$（最高 400 kHz）与 3 线 / 4 线 SPI（最高 10 MHz） |
| **默认 $I^2C$ 地址** | `0x18`（`SDO`/`ALT` 引脚为低电平 / 未连接） |
| **备选 $I^2C$ 地址** | `0x19`（`SDO`/`ALT` 引脚接高电平至 3.3V） |
| **满量程加速度范围** | $\pm 2g, \pm 4g, \pm 8g, \pm 16g$ |
| **输出分辨率** | 10 位（普通）、12 位（高分辨率）、8 位（低功耗） |
| **活动电流消耗** | $11\ \mu\text{A}$（50 Hz 普通模式）/ $0.5\ \mu\text{A}$ 掉电 |

## 引脚图

```pinout
module
```

扩展板模块配有 8 引脚 0.1"（2.54 mm）排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` / `SPC` | 数字输入 | $I^2C$ 时钟 / SPI 时钟 |
| 4 | `SDA` / `SDI` | 数字输入 / 输出 | $I^2C$ 数据 / SPI 串行数据输入 |
| 5 | `SDO` / `ALT` | 数字输出 | SPI 串行数据输出 / $I^2C$ 地址位 0（低 = `0x18`，高 = `0x19`） |
| 6 | `CS` | 数字输入 | SPI 片选（高 = $I^2C$ 模式，低 = SPI 模式） |
| 7 | `INT1` | 数字输出 | 可编程中断线 1（自由落体 / 运动触发） |
| 8 | `INT2` | 数字输出 | 可编程中断线 2（单击 / 双击触发） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 普通模式电流 | $I_{norm}$ | — | 11 | 20 | µA | $f_{ODR} = 50\text{ Hz}$，$V_{DD} = 2.5\text{V}$ |
| 低功耗电流 | $I_{low}$ | — | 2 | 4 | µA | $f_{ODR} = 1\text{ Hz}$，低功耗模式 |
| 掉电电流 | $I_{pd}$ | — | 0.5 | 1.0 | µA | 关断状态 |
| 灵敏度（$\pm 2g$） | $S_{2g}$ | — | 1 | — | mg/digit | 16 位左对齐 |
| 灵敏度（$\pm 16g$） | $S_{16g}$ | — | 12 | — | mg/digit | 16 位左对齐 |
| 输出数据速率 | $f_{ODR}$ | 1 | 100 | 5376 | Hz | 通过 `CTRL_REG1` 配置 |

## 寄存器映射

| 地址 | 寄存器 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| `0x0F` | `WHO_AM_I` | 读 | `0x33` | 器件识别寄存器（始终返回 `0x33`） |
| `0x20` | `CTRL_REG1` | 读/写 | `0x07` | 数据速率（$ODR$）、低功耗模式使能、X/Y/Z 使能 |
| `0x23` | `CTRL_REG4` | 读/写 | `0x00` | 满量程选择（$\pm 2g / \pm 4g / \pm 8g / \pm 16g$）、高分辨率 |
| `0x28`–`0x29` | `OUT_X_L` / `H` | 读 | — | X 轴加速度输出字节 |
| `0x2A`–`0x2B` | `OUT_Y_L` / `H` | 读 | — | Y 轴加速度输出字节 |
| `0x2C`–`0x2D` | `OUT_Z_L` / `H` | 读 | — | Z 轴加速度输出字节 |
| `0x38` | `CLICK_CFG` | 读/写 | `0x00` | 单击 / 双击中断配置 |

## 接线

| LIS3DH 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块包含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CS`  | | 3.3V / 5V | 3.3V | **$I^2C$ 模式下必须拉高** |
| `SDO` | | GND | GND | 接 GND 为 `0x18`，接 VCC 为 `0x19` |

## 示例

```cpp
#include <Wire.h>
#include <Adafruit_LIS3DH.h>
#include <Adafruit_Sensor.h>

Adafruit_LIS3DH lis = Adafruit_LIS3DH();

void setup() {
  Serial.begin(115200);
  Serial.println("LIS3DH Test!");

  // 使用默认地址 0x18 初始化 I2C
  if (!lis.begin(0x18)) {
    Serial.println("Could not find LIS3DH! Check CS and SDO pins.");
    while (1);
  }
  Serial.println("LIS3DH found!");

  lis.setRange(LIS3DH_RANGE_4_G);   // 2、4、8 或 16 G
  Serial.print("Range set to: 4G");
}

void loop() {
  sensors_event_t event;
  lis.getEvent(&event);

  Serial.print("X: "); Serial.print(event.acceleration.x); Serial.print(" m/s^2 ");
  Serial.print("Y: "); Serial.print(event.acceleration.y); Serial.print(" m/s^2 ");
  Serial.print("Z: "); Serial.print(event.acceleration.z); Serial.println(" m/s^2");

  delay(200);
}
```

## 常见错误

- **在 $I^2C$ 方案中让 `CS` 悬空：** 如果 `CS` 未连接，LIS3DH 会默认进入 SPI 模式或在协议模式之间随机切换。**在 $I^2C$ 模式下务必把 `CS` 上拉到 $V_{CC}$。**
- **误以为 16 位原始值是右对齐的：** 原始加速度输出寄存器（`OUT_X_L` / `OUT_X_H`）是**左对齐**的。在普通（12 位）模式下将原始 16 位值右移 4 位，在低功耗（10 位）模式下右移 6 位。
- **地址跳线错误：** 将 `SDO` 拉高会把 $I^2C$ 地址从 `0x18` 变为 `0x19`。

## 备注

- **LIS3DH 与 ADXL345 对比：** LIS3DH 可在低至 1.71V 的电源下工作，且活动电流（$11\ \mu\text{A}$ 对比 $145\ \mu\text{A}$）显著低于 ADXL345，因此非常适合纽扣电池供电应用。
