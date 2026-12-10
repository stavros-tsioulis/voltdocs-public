## 概述

**HM3301**（Seeed Studio Grove 激光 PM2.5 传感器）是一款专为实时空气质量监测而设计的光学颗粒物（PM）传感器。它封装在紧凑的金属屏蔽外壳中，配有 4 针 Grove $I^2C$ 连接器，集成了半导体激光二极管、内部微型风扇、光散射收集光学元件和光电探测器。

该传感器基于 **光散射** 原理工作，持续将环境空气抽过激光束。当空气中的颗粒物（$0.3\ \mu\text{m}$ 至 $10.0\ \mu\text{m}$）穿过光束时，散射光信号由内部算法处理，通过 $I^2C$ 总线（`0x40`）计算出 **PM1.0、PM2.5 和 PM10** 的实时质量浓度（单位 $\mu\text{g/m}^3$）。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.5 V DC（标称 5.0 V） |
| **接口** | $I^2C$（最高 100 kHz），通过 Grove 连接器 |
| **固定 $I^2C$ 地址** | `0x40` |
| **可检测颗粒物尺寸** | $0.3\ \mu\text{m}, 0.5\ \mu\text{m}, 1.0\ \mu\text{m}, 2.5\ \mu\text{m}, 5.0\ \mu\text{m}, 10.0\ \mu\text{m}$ |
| **浓度范围** | $1\ \mu\text{g/m}^3$ 至 $1000\ \mu\text{g/m}^3$（PM2.5 / PM10） |
| **预热时间** | 上电后 30 秒 |
| **采样数据输出** | 29 字节二进制遥测帧（PM1.0、PM2.5、PM10 标准值与大气环境值） |
| **工作电流** | 工作时 $120\text{ mA}$（风扇运转）/ 待机 $2\text{ mA}$ |

## 引脚分布（Grove 4 针连接器排针）

```pinout
module
```

| 引脚 | 线色 | 名称 | 类型 | 说明 |
|---|---|---|---|---|
| 1 | 黄色 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 2 | 白色 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 3 | 红色 | `VCC` | 电源 | 供电电源（+3.3 V 至 +5.5 V DC） |
| 4 | 黑色 | `GND` | 电源 | 接地参考（0 V） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 3.3 | 5.0 | 5.5 | V | 直流电源输入 |
| 工作电流（风扇开启）| $I_{active}$| — | 120 | 150 | mA | 激光二极管和风扇运转 |
| 待机电流 | $I_{sb}$ | — | 2.0 | — | mA | 低功耗睡眠模式 |
| PM2.5 质量精度 | $Acc_{PM2.5}$| -10% | $\pm 5\%$ | +10% | — | 在 0 至 100 µg/m³ 范围内 |
| 计数效率 | $Eff_{count}$| 50% at $0.3\mu\text{m}$ | 98% at $\ge 0.5\mu\text{m}$ | — | — | 颗粒计数效率 |
| 数据更新频率 | $f_{update}$| — | 1.0 | — | Hz | 每秒 1 帧 |
| 工作温度 | $T_{opr}$ | -10 | — | 60 | °C | 无凝露湿度 |

## $I^2C$ 遥测帧结构

从 $I^2C$ 地址 `0x40` 读取 29 字节时，HM3301 返回按 16 位大端整数格式化的二进制数据：

- **字节 0–1：** 传感器探头 / 校验 ID。
- **字节 6–7：** **PM1.0 标准浓度（$\mu\text{g/m}^3$）。**
- **字节 8–9：** **PM2.5 标准浓度（$\mu\text{g/m}^3$）。**
- **字节 10–11：** **PM10 标准浓度（$\mu\text{g/m}^3$）。**
- **字节 12–13：** **PM1.0 大气环境浓度（$\mu\text{g/m}^3$）。**
- **字节 14–15：** **PM2.5 大气环境浓度（$\mu\text{g/m}^3$）。**
- **字节 16–17：** **PM10 大气环境浓度（$\mu\text{g/m}^3$）。**
- **字节 28：** 校验和字节（字节 0 至 27 的 8 位和）。

## 接线

| HM3301 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| 红色（`VCC`） | | 5V / 3.3V | 5V | 为内部风扇和激光器供电 |
| 黑色（`GND`） | | GND | GND | 系统地 |
| 黄色（`SCL`）| | A5 | GPIO 22 | $I^2C$ 时钟 |
| 白色（`SDA`） | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Seeed_PM2_5_sensor_HM3301 库）

```cpp
#include <Wire.h>
#include <Seeed_HM3301.h>

HM3301 sensor;
uint8_t buf[30];

void setup() {
  Serial.begin(115200);
  Wire.begin();

  Serial.println("HM3301 Laser PM2.5 Sensor Test");

  if (sensor.init()) {
    Serial.println("HM3301 initialization failed! Check I2C wiring.");
    while (1);
  }
}

void loop() {
  if (sensor.read_sensor_value(buf, 29)) {
    Serial.println("Error reading HM3301 data");
  } else {
    // Parse 16-bit big-endian PM values from buffer
    uint16_t pm1_0 = (uint16_t)buf[12] << 8 | buf[13];
    uint16_t pm2_5 = (uint16_t)buf[14] << 8 | buf[15];
    uint16_t pm10  = (uint16_t)buf[16] << 8 | buf[17];

    Serial.print("PM1.0: "); Serial.print(pm1_0); Serial.print(" µg/m³");
    Serial.print(" | PM2.5: "); Serial.print(pm2_5); Serial.print(" µg/m³");
    Serial.print(" | PM10: "); Serial.print(pm10); Serial.println(" µg/m³");
  }

  delay(2000);
}
```

## 常见错误

- **堵塞进气口：** 金属外壳上有专门的进风口和出风口。将通风口堵住或密封在密闭箱内会阻止环境空气流动，导致颗粒物读数为零。
- **在 30 秒预热完成前读取：** 内部风扇需要 30 秒才能在激光束上建立稳定的层流。

## 注意事项

- **HM3301 与 PMS5003 及 SDS011 对比：** HM3301 使用 $I^2C$（0x40）和 Grove 连接器；PMS5003 和 SDS011 使用 UART 串口通信。
