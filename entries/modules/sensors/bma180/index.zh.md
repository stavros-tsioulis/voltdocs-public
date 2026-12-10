## 概述

**BMA180** 是 Bosch Sensortec 制造的 14 位三轴超高性能数字 MEMS 加速度计。它可通过 $I^2C$ 或 SPI 工作，具有超低噪声、高分辨率（$\pm 1g$ 时 $0.13\text{ mg/LSB}$）以及七个可编程满量程加速度范围（$\pm 1g, \pm 1.5g, \pm 2g, \pm 3g, \pm 4g, \pm 8g, \pm 16g$）。

BMA180 配备可编程低通滤波、自检功能、板上温度传感器，以及用于敲击、倾斜和方向检测的中断发生器，曾是早期 SparkFun 和 Adafruit 高精度运动传感转接板上的主力元件。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 LDO 的转接模块） |
| **IC 供电电压（`VDD`）** | 1.62 V 至 3.6 V DC（标称 2.4 V） |
| **接口** | $I^2C$（最高 400 kHz）与 4 线 SPI（最高 10 MHz） |
| **默认 $I^2C$ 地址** | `0x40`（`SDO` 引脚为低 / 悬空） |
| **备用 $I^2C$ 地址** | `0x41`（`SDO` 引脚接 3.3V 为高） |
| **满量程范围** | $\pm 1g, \pm 1.5g, \pm 2g, \pm 3g, \pm 4g, \pm 8g, \pm 16g$ |
| **分辨率** | 14 位二进制补码 |
| **电流消耗** | 活动 $650\ \mu\text{A}$ / 睡眠 $0.1\ \mu\text{A}$ |

## 引脚分布

```pinout
module
```

标准 8 引脚 0.1"（2.54 mm）转接模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCK` / `SCL` | 数字输入 | $I^2C$ 时钟 / SPI 时钟 |
| 4 | `SDO` / `ADDR`| 数字输出 | SPI 数据输出 / $I^2C$ 地址位 0（低 = `0x40`，高 = `0x41`） |
| 5 | `SDI` / `SDA` | 数字输入 / 输出 | $I^2C$ 数据 / SPI 串行数据输入 |
| 6 | `CS` | 数字输入 | SPI 片选（高电平 = $I^2C$ 模式，低电平 = SPI 模式） |
| 7 | `INT` / `INT1` | 数字输出 | 可编程中断输出线 |
| 8 | `VIO` | 电源 | 逻辑参考电压（1.62V 至 3.6V） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | DC |
| 工作电源电流 | $I_{CC}$ | — | 650 | 950 | µA | 全速工作 |
| 待机电流 | $I_{sb}$ | — | 0.1 | 1.0 | µA | 睡眠模式 |
| 灵敏度（$\pm 1g$） | $S_{1g}$ | — | 8192 | — | LSB/g | 14 位（$0.13\text{ mg/LSB}$） |
| 灵敏度（$\pm 2g$） | $S_{2g}$ | — | 4096 | — | LSB/g | 14 位（$0.24\text{ mg/LSB}$） |
| 灵敏度（$\pm 16g$） | $S_{16g}$ | — | 512 | — | LSB/g | 14 位（$1.95\text{ mg/LSB}$） |
| 带宽截止频率 | $f_{BW}$ | 10 | 150 | 1200 | Hz | 可配置数字低通滤波器 |

## 寄存器映射与校准

| 地址 | 寄存器 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| `0x00` | `CHIP_ID` | 读 | `0x03` | 芯片识别字节（返回 `0x03`） |
| `0x02`–`0x07` | `ACC_X/Y/Z` | 读 | — | 14 位二进制补码加速度数据（`LSB` 位 0 = 1 表示有新数据） |
| `0x08` | `TEMP` | 读 | — | 8 位有符号温度读数（每 LSB $0.5^\circ\text{C}$） |
| `0x0D` | `CTRL_REG0` | 读/写 | `0x00` | 控制寄存器 0（EE_W 使能位 4 解锁寄存器写入） |
| `0x20` | `CTRL_REG3` | 读/写 | `0x00` | 满量程范围（`range` 位 3–1：`000` = $\pm 1g$，`010` = $\pm 2g$） |

$$ \text{Acceleration } (g) = \frac{\text{Raw 14-bit Signed Value}}{\text{Sensitivity (LSB/g)}} $$

## 接线

| BMA180 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 模块含 3.3V 稳压器 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `CS`  | | 3.3V / 5V | 3.3V | **拉高以进入 $I^2C$ 模式** |

## 示例

```cpp
#include <Wire.h>

#define BMA180_ADDR 0x40

void setup() {
  Serial.begin(9600);
  Wire.begin();

  // 在 CTRL_REG0 中解锁 EEPROM 写入权限
  Wire.beginTransmission(BMA180_ADDR);
  Wire.write(0x0D);
  Wire.write(0x10); // 置位 EE_W 位
  Wire.endTransmission();

  // 在 CTRL_REG3 中把量程设为 +/- 2g
  Wire.beginTransmission(BMA180_ADDR);
  Wire.write(0x20);
  Wire.write(0x04); // range = 2g（位 3:1 = 010）
  Wire.endTransmission();
}

void loop() {
  Wire.beginTransmission(BMA180_ADDR);
  Wire.write(0x02); // 读取 ACC_X 低字节
  Wire.endTransmission();

  Wire.requestFrom(BMA180_ADDR, 6);
  if (Wire.available() >= 6) {
    int16_t x = (Wire.read() | (Wire.read() << 8)) >> 2;
    int16_t y = (Wire.read() | (Wire.read() << 8)) >> 2;
    int16_t z = (Wire.read() | (Wire.read() << 8)) >> 2;

    float gx = x / 4096.0;
    float gy = y / 4096.0;
    float gz = z / 4096.0;

    Serial.print("X: "); Serial.print(gx); Serial.print(" g\t");
    Serial.print("Y: "); Serial.print(gy); Serial.print(" g\t");
    Serial.print("Z: "); Serial.print(gz); Serial.println(" g");
  }

  delay(200);
}
```

## 常见错误

- **写寄存器前忘记解锁 `EE_W` 位：** 若未设置 `CTRL_REG0`（`0x0D`）的位 4，写配置寄存器会被忽略。
- **没有把 14 位数据右移 2 位：** 14 位加速度数据以左对齐方式存放在 2 个字节中。低字节的位 0–1 包含状态标志，因此原始 16 位读数必须右移 2 位（`>> 2`）。

## 备注

- **BMA180 与 BMA280 对比：** 在新设计中，BMA180 已基本被 Bosch BMA280 和 BMA400 系列取代。
