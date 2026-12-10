## 概述

**PCF8563** 是 NXP Semiconductors 制造的低功耗 CMOS 实时时钟（RTC）与日历 IC。搭配 $32.768\text{ kHz}$ 石英音叉晶振和 3V 纽扣后备电池（CR1220 / CR2032），即使主系统电源完全断开，它也能继续计时。

PCF8563 可低至 **$1.0\text{V}$ DC** 工作，后备供电电流仅 **$0.25\ \mu\text{A}$**，通过 **$I^2C$ 接口（`0x51`）**提供完整的 BCD 格式时间寄存器（秒、分、时、日、星期、月、世纪和年）。它具备可编程倒计时定时器、闹钟中断输出（`INT`）以及可编程方波时钟输出（`CLKOUT`）。

## 快速参考

| | |
|---|---|
| **工作电压（`VDD`）** | 1.8 V 至 5.5 V DC（1.0 V 至 5.5 V 计时备份） |
| **接口** | $I^2C$ 快速模式（最高 400 kHz） |
| **固定 $I^2C$ 地址** | `0x51` |
| **晶振频率** | $32.768\text{ kHz}$（$C_L = 12.5\text{ pF}$） |
| **备份功耗** | $VDD = 3.0\text{V}$ 时典型 $0.25\ \mu\text{A}$ |
| **计时字段** | 秒、分、时、日、星期、月、世纪、年 |
| **时钟输出（`CLKOUT`）** | 可编程 $32.768\text{ kHz}、1.024\text{ kHz}、32\text{ Hz}$ 或 $1\text{ Hz}$ 输出 |
| **中断输出（`INT`）**| 低电平有效开漏输出（闹钟触发 / 倒计时定时器） |

## 引脚分布（8 引脚 SOIC 与模块排针）

```pinout
module
```

```
             ┌───┴───┐
         OSCI ─┤ 1   8├─ VDD
        OSCO ─┤ 2    7├─ CLKOUT
         INT ─┤ 3    6├─ SCL
         VSS ─┤ 4    5├─ SDA
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `OSCI` | 模拟输入 | $32.768\text{ kHz}$ 晶振振荡器输入 |
| 2 | `OSCO` | 模拟输出 | $32.768\text{ kHz}$ 晶振振荡器输出 |
| 3 | `INT` | 数字输出 | 低电平有效开漏中断输出引脚 |
| 4 | `VSS` | 电源 | 接地参考（0 V） |
| 5 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 6 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 7 | `CLKOUT` | 数字输出 | 方波时钟输出引脚（开漏） |
| 8 | `VDD` | 电源 | 供电电源输入（+1.8 V 至 +5.5 V DC） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（工作）| $V_{DD}$ | 1.8 | 3.3 | 5.5 | V | $I^2C$ 总线工作 |
| 计时电压 | $V_{clock}$| 1.0 | — | 5.5 | V | 晶振振荡器运行 |
| 备份电流 | $I_{DD\_bkp}$| — | 0.25 | 0.8 | µA | $V_{DD} = 3.0\text{V}$，$I^2C$ 空闲 |
| 低电压检测门限| $V_{LOW}$ | — | 1.0 | 1.3 | V | $V_{DD} < V_{LOW}$ 时置完整性标志 |
| $I^2C$ 总线频率 | $f_{SCL}$ | 0 | — | 400 | kHz | 快速模式 |

## $I^2C$ 寄存器映射与 BCD 格式

时间寄存器以**二进制编码的十进制（BCD）**存储：

| 地址 | 寄存器名称 | 位范围 | 格式 / 范围 |
|---|---|---|---|
| `0x02` | VL_Seconds | 位 6–0 | 00–59 BCD（位 7 = `VL` 电压过低完整性标志） |
| `0x03` | Minutes | 位 6–0 | 00–59 BCD |
| `0x04` | Hours | 位 5–0 | 00–23 BCD |
| `0x05` | Days | 位 5–0 | 01–31 BCD |
| `0x06` | Weekdays | 位 2–0 | 0–6（星期日 = 0） |
| `0x07` | Century_Months| 位 4–0 | 01–12 BCD（位 7 = 世纪位） |
| `0x08` | Years | 位 7–0 | 00–99 BCD |

$$ \text{DecToBcd}(val) = \left( \frac{val}{10} \ll 4 \right) | (val \% 10) $$

$$ \text{BcdToDec}(val) = \left( (val \gg 4) \times 10 \right) + (val \& 0x0F) $$

## 接线

| PCF8563 模块引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |

## 示例（Arduino RTClib / PCF8563 库）

```cpp
#include <Wire.h>
#include "RTClib.h"

RTC_PCF8563 rtc;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  if (!rtc.begin()) {
    Serial.println("Couldn't find PCF8563 RTC!");
    while (1);
  }

  if (rtc.lostPower()) {
    Serial.println("PCF8563 lost power, setting time to compile time!");
    rtc.adjust(DateTime(F(__DATE__), F(__TIME__)));
  }
}

void loop() {
  DateTime now = rtc.now();

  Serial.print(now.year(), DEC); Serial.print('/');
  Serial.print(now.month(), DEC); Serial.print('/');
  Serial.print(now.day(), DEC); Serial.print(" ");
  Serial.print(now.hour(), DEC); Serial.print(':');
  Serial.print(now.minute(), DEC); Serial.print(':');
  Serial.print(now.second(), DEC); Serial.println();

  delay(1000);
}
```

## 常见错误

- **忽略 `VL`（电压过低）标志：** 秒寄存器（`0x02`）的位 7 是 `VL` 标志。若后备电池电压降到 $1.0\text{V}$ 以下，`VL` 会置 1，表示内部时间数据已损坏，必须通过 NTP/GPS 重新同步。
- **忘记在 `INT` / `CLKOUT` 加上拉电阻：** `INT` 和 `CLKOUT` 是开漏输出，需要外部 $10\text{ k}\Omega$ 上拉电阻接到 $V_{DD}$。

## 备注

- **PCF8563 与 DS1307、DS3231 对比：** PCF8563 可低至 1.0V 工作，备份电流 $0.25\ \mu\text{A}$；DS1307 主电源需要 4.5V；DS3231 内置 TCXO 晶振，可提供 $\pm 2\text{ ppm}$ 温度补偿。
