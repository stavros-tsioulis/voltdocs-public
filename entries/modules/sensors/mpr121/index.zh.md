## 概述

**MPR121** 是由 NXP Semiconductors 制造的 12 通道电容触摸感应控制器。它通过 $I^2C$ 通信，可将多达 12 个独立导电表面（铜焊盘、导电漆、水果、金属箔）转换为独立的触摸和接近输入。

MPR121 内置状态机，可持续测量电极电容、执行硬件数字滤波并不断更新基线参考电平，从而自动适应环境变化（湿度、温度、灰尘）。电极 `ELE4` 至 `ELE11` 可兼作 8 个独立的 LED 驱动 GPIO 输出引脚，使该 IC 非常适合触摸键盘、互动装置和乐器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 的扩展板模块） |
| **IC 电源电压（`VDD`）** | 1.71 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x5A`（`ADDR` 引脚接 GND） |
| **可配置 $I^2C$ 地址**| `0x5A`（GND）、`0x5B`（3.3V）、`0x5C`（SDA）、`0x5D`（SCL） |
| **触摸电极** | 12 个通道（`ELE0` 至 `ELE11`） |
| **低功耗电流** | 16 ms 采样间隔时 $29\ \mu\text{A}$ / 待机 $3\ \mu\text{A}$ |
| **中断线** | 低电平有效 `IRQ` 引脚（触摸 / 释放事件时触发） |

## 引脚图

```pinout
module
```

标准扩展板 / Raspberry Pi HAT 排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` / `3.3V` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `IRQ` | 数字输出 | 低电平有效中断输出（需要上拉） |
| 6 | `ADDR` | 数字输入 | $I^2C$ 地址选择引脚 |
| 7–18| `ELE0`–`ELE11`| 触摸输入 | 电容电极焊盘 0 至 11 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{DD}$ | — | 29 | 40 | µA | 16 ms 采样周期 |
| 待机电流 | $I_{sb}$ | — | 3 | 8 | µA | 停止模式 |
| 电极电容范围| $C_{elec}$ | 10 | — | 2000 | pF | 每个电极通道 |
| 充电电流 | $I_{charge}$| 1 | 16 | 63 | µA | 可编程恒流源 |
| 充电时间 | $t_{charge}$| 0.5 | 1 | 32 | µs | 可编程充电时长 |
| 工作温度 | $T_{opr}$ | -40 | — | 85 | °C | 环境温度 |

## 工作原理与基线跟踪

对于每个电极引脚（`ELE0`–`ELE11`），MPR121 施加恒定电流（$I_{charge}$）固定时长（$t_{charge}$），并测量电极电容 $C$ 上产生的电压：

$$ V = \frac{I_{charge} \times t_{charge}}{C} $$

当手指接近电极时，人体电容会增大总电容 $C$，使测得的电压 $V$ 降至校准基线以下。如果差值超过可编程的**触摸阈值**（`0x41`–`0x57`），则记录一次触摸事件。

## 接线

| MPR121 引脚 | → | Arduino Uno | ESP32 / Raspberry Pi | 备注 |
|---|---|---|---|---|
| `VCC` | | 3.3V | 3.3V | 由 3.3V 电源轨供电 |
| `GND` | | GND | GND | 共用系统地 |
| `SCL` | | A5 | GPIO 22 / Pin 5 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 / Pin 3 | $I^2C$ 数据 |
| `IRQ` | | 数字 D2 | GPIO 4 / Pin 11 | 低电平有效中断（可选） |

## 示例（Arduino Adafruit_MPR121）

```cpp
#include <Wire.h>
#include "Adafruit_MPR121.h"

Adafruit_MPR121 cap = Adafruit_MPR121();

// 记录上次被触摸的引脚
uint16_t lasttouched = 0;
uint16_t currtouched = 0;

void setup() {
  Serial.begin(9600);
  while (!Serial);

  Serial.println("Adafruit MPR121 Capacitive Touch sensor test");
  
  // 默认地址 0x5A
  if (!cap.begin(0x5A)) {
    Serial.println("MPR121 not found, check wiring!");
    while (1);
  }
  Serial.println("MPR121 found!");
}

void loop() {
  currtouched = cap.touched();
  
  for (uint8_t i=0; i<12; i++) {
    // 检查电极 i 是否刚被触摸
    if ((currtouched & _BV(i)) && !(lasttouched & _BV(i)) ) {
      Serial.print("Electrode "); Serial.print(i); Serial.println(" touched");
    }
    // 检查电极 i 是否刚被释放
    if (!(currtouched & _BV(i)) && (lasttouched & _BV(i)) ) {
      Serial.print("Electrode "); Serial.print(i); Serial.println(" released");
    }
  }

  lasttouched = currtouched;
  delay(100);
}
```

## 常见错误

- **使用过长的非屏蔽导线连接电极：** 长引线会增加寄生电容（$>200\text{ pF}$），使 MPR121 基线跟踪器饱和并无法检测触摸。请将电极引线保持在 $20\text{ cm}$ 以下。
- **上电校准期间触碰电极引线：** MPR121 在复位后立即初始化基线值。上电期间触碰电极会设置错误的高基线，导致该引脚在复位前无响应。

## 备注

- **MPR121 与 TTP229 对比：** MPR121 具备动态基线自动校准；TTP229 使用静态阈值比较。
