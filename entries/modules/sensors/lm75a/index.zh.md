## 概述

**LM75A** 是一款 11 位数字温度传感器与温度看门狗，由 NXP Semiconductors、Texas Instruments 和 Maxim Integrated 制造。它通过 $I^2C$ 总线工作，可测量 **$-55^\circ\text{C}$ 至 $+125^\circ\text{C}$** 的环境温度，分辨率为 $0.125^\circ\text{C}$（$1/8^\circ\text{C}$），精度为 $\pm 2.0^\circ\text{C}$。

LM75A 配有专用的开漏过温关断（`OS`）输出引脚，可作为独立的可编程硬件恒温器（温度看门狗）使用：当温度超过编程的 `T_OS` 上限阈值时，将 `OS` 引脚拉低；当温度降至 `T_HYST` 迟滞阈值以下时，释放该引脚。它广泛用于服务器机架监控、3D 打印机外壳热保护以及 ESPHome 环境节点。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.8 V 至 5.5 V DC |
| **接口** | $I^2C$（最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x48`（$A_0, A_1, A_2 \to \text{GND}$） |
| **可配置地址** | 8 个硬件地址（通过 $A_0, A_1, A_2$ 引脚选择 `0x48` 至 `0x4F`） |
| **温度范围** | $-55^\circ\text{C}$ 至 $+125^\circ\text{C}$ |
| **ADC 分辨率** | 11 位（每 LSB $0.125^\circ\text{C}$） |
| **温度报警（`OS`）** | 开漏中断 / 恒温控制输出 |
| **工作电流** | 活动 $250\ \mu\text{A}$ / 关断 $1.0\ \mu\text{A}$ |

## 引脚图（SOIC-8 / TSSOP-8 封装与扩展板排针）

```pinout
ic
```

```
             ┌───┴───┐
         SDA ─┤ 1    8├─ VCC
         SCL ─┤ 2    7├─ A0
          OS ─┤ 3    6├─ A1
         GND ─┤ 4    5├─ A2
             └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 2 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 3 | `OS` | 开漏输出 | 过温关断报警引脚 |
| 4 | `GND` | 电源 | 地参考（0 V） |
| 5 | `A2` | 数字输入 | $I^2C$ 地址位 2 |
| 6 | `A1` | 数字输入 | $I^2C$ 地址位 1 |
| 7 | `A0` | 数字输入 | $I^2C$ 地址位 0 |
| 8 | `VCC` | 电源 | 电源输入（+2.8 V 至 +5.5 V DC） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{CC}$ | 2.8 | 3.3 / 5.0 | 5.5 | V | DC |
| 温度精度（$-25\dots 100^\circ\text{C}$） | $T_{acc1}$ | -2.0 | $\pm 1.0$ | +2.0 | °C | 主要工作范围 |
| 温度精度（$-55\dots 125^\circ\text{C}$） | $T_{acc2}$ | -3.0 | $\pm 1.5$ | +3.0 | °C | 扩展范围 |
| 分辨率 | $T_{res}$ | — | 0.125 | — | °C | 11 位二进制补码 |
| 转换时间 | $t_{conv}$ | — | 100 | 300 | ms | 单次转换 |
| 关断电流 | $I_{sd}$ | — | 1.0 | 3.5 | µA | 软件关断模式 |

## 寄存器映射与数据格式

温度数据寄存器（`0x00`）以 11 位二进制补码格式（左对齐）返回 2 个字节：

- **字节 1：** 温度的整数位 10–3。
- **字节 2（位 7–5）：** 温度的小数位 2–0（每计数 $0.125^\circ\text{C}$）。

$$ \text{Temperature } (^\circ\text{C}) = \frac{\text{Raw 11-Bit Signed Value}}{8} = \frac{\text{(Byte 1 } \ll 3) \mid (\text{Byte 2 } \gg 5)}{8} $$

## 接线

| LM75A 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `OS`  | | 数字 D2 | GPIO 4 | 开漏报警引脚（需要 $10\text{ k}\Omega$ 上拉） |

## 示例

```cpp
#include <Wire.h>

#define LM75A_ADDR 0x48

void setup() {
  Serial.begin(9600);
  Wire.begin();
}

void loop() {
  Wire.beginTransmission(LM75A_ADDR);
  Wire.write(0x00); // 选择温度寄存器
  Wire.endTransmission();

  Wire.requestFrom(LM75A_ADDR, 2);
  if (Wire.available() >= 2) {
    int16_t raw = (Wire.read() << 8) | Wire.read();
    // 右移 5 位以获得 11 位有符号值
    raw >>= 5;
    
    // 处理 11 位符号扩展
    if (raw & (1 << 10)) {
      raw |= 0xF800; // 对负值进行符号扩展
    }

    float tempC = raw * 0.125;
    Serial.print("LM75A Temperature: "); Serial.print(tempC); Serial.println(" °C");
  }

  delay(1000);
}
```

## 常见错误

- **没有将第 2 个字节右移 5 位：** LM75A 的 11 位读数在 2 个字节中左对齐排列。若不右移 5 位而直接读取原始 16 位整数，得到的值会被放大 32 倍。
- **地址引脚 $A_0, A_1, A_2$ 悬空：** 对于裸 DIP/SOIC IC 封装，应将 $A_0, A_1, A_2$ 接到 GND 或 $V_{CC}$ 以锁定 $I^2C$ 地址。

## 备注

- **LM75A 与 TMP102 对比：** LM75A 为 11 位（$0.125^\circ\text{C}$）；TMP102 为 12 位（$0.0625^\circ\text{C}$）。两者的寄存器结构几乎相同。
