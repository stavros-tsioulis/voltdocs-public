## 概述

**PiJuice HAT** 是 Pi Supply（Nebra）为 Raspberry Pi（兼容 Pi 5、4B、3B+、3A+、Zero 和 Zero 2 W）设计的智能硬件不间断电源（UPS）与电池管理 HAT。

板载 **STM32 微控制器**、**1820 mAh Motorola BP6X LiPo 电池**（可更换，并可扩展至 12,000+ mAh 的更大 LiPo/LiFePO4 电芯）、硬件实时时钟（RTC）、两颗可编程 RGB 状态 LED 以及软电源按键，使 PiJuice HAT 在市电断电期间仍能保持 7×24 小时不间断运行。它通过 $I^2C$（**`0x14`**）输出电池电量百分比、充电电流、电压和温度遥测数据。

## 快速参考

| | |
|---|---|
| **输入电源** | 通过 Micro-USB / USB-C / 太阳能排针输入 4.2V 至 10V DC |
| **输出电源** | 标称 5 V，可向 Raspberry Pi GPIO 5 V 电源轨持续输出最高 2.5 A |
| **默认电池** | 1820 mAh Motorola BP6X LiPo 电芯（随附） |
| **接口** | $I^2C$（默认 `0x14`，可通过软件配置） |
| **电源管理 MCU**| 板载 STM32F030C8T6 32 位 ARM Cortex-M0 |
| **电池电量计** | LC709203F 电池容量电量计 IC |
| **电池充电 IC** | TI BQ24160 高集成度开关模式充电器 |
| **硬件 RTC** | 集成实时时钟，支持闹钟唤醒 |
| **太阳能输入** | 板载专用太阳能板充电焊盘（4.2V–10V） |

## Raspberry Pi 40 引脚排针

该图以 Raspberry Pi 物理引脚编号展示完整的 P1 堆叠连接器。PiJuice 使用 5 V 与地电源轨以及 I²C 引脚 3 和 5。引脚 27 和 28 连接到 HAT 识别 EEPROM。其余 GPIO 线路直通给其他硬件。参见 [Pi Supply 硬件引脚说明](https://github.com/PiSupply/PiJuice/blob/master/Hardware/README.md) 和 [Raspberry Pi GPIO 参考](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio)。

```pinout
module
```

| 物理引脚 | 信号 | PiJuice 功能 |
|---|---|---|
| 2, 4 | `5V` | 共用 5 V 电源轨；PiJuice 可由电池为其供电，也可从 Pi 侧接受输入 |
| 3 | `GPIO2 / SDA1` | 到控制器的 I²C 数据线（默认 `0x14`） |
| 5 | `GPIO3 / SCL1` | 到控制器的 I²C 时钟线 |
| 6, 9, 14, 20, 25, 30, 34, 39 | `GND` | 共用地 |
| 27, 28 | `ID_SD`, `ID_SC` | HAT 识别 EEPROM；复用前请查阅硬件指南 |

Micro-USB 输入和太阳能端子位于 PiJuice PCB 上，独立于 Raspberry Pi 40 引脚连接器。

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 充电输入电压 | $V_{in}$ | 4.2 | 5.0 | 10.0 | V | Micro-USB / 太阳能输入 |
| 稳压输出电压 | $V_{out}$ | — | 5.0 | — | V | 标称 5 V 电源轨；Pi Supply 报告开关模式中等负载时约为 5.07 V |
| 连续输出电流| $I_{out}$ | — | 2.5 | 3.0 | A | 峰值突发输出 |
| 随附电池容量| $Cap$ | — | 1820 | — | mAh | 标准 BP6X LiPo 电芯 |
| 待机休眠电流 | $I_{sleep}$| — | 20 | — | µA | 低功耗深度休眠 |
| 工作温度 | $T_{opr}$ | -20 | — | 60 | °C | 60°C 时热保护关断 |

## 软电源按键与自动关机功能

- **软关机：** 按下板载电源键会启动优雅的操作系统关机脚本（`sudo shutdown -h now`），然后切断供给 Pi 的 5V 电源。
- **恢复供电时自动开机：** 当市电或太阳能恢复后，一旦电池达到可配置的充电阈值（例如 $>15\%$），PiJuice 会自动为 Pi 加电。
- **看门狗定时器：** 板载 MCU 充当硬件看门狗定时器；若 Pi 的操作系统卡死，PiJuice 会重新上下电 5V 电源轨。

## 接线（独立 Raspberry Pi 集成）

只需将 PiJuice HAT 插装到任意 Raspberry Pi 型号的 40 引脚 GPIO 排针上。请将主 USB 电源接到 **PiJuice USB 端口**，而不是 Raspberry Pi 的 USB 端口。

## 示例（Python `pijuice` 库）

```python
import time
from pijuice import PiJuice

# 连接到 PiJuice I2C 接口（地址 0x14）
pijuice = PiJuice(1, 0x14)

# 查询电池状态与充电百分比
status = pijuice.status.GetStatus()
charge = pijuice.status.GetChargeLevel()
voltage = pijuice.status.GetBatteryVoltage()
current = pijuice.status.GetBatteryCurrent()

print("--- PiJuice HAT Telemetry ---")
print(f"Battery Charge Level: {charge['data']}%")
print(f"Battery Voltage: {voltage['data']} mV")
print(f"Battery Current: {current['data']} mA")
print(f"Power Input Status: {status['data']['powerInput']}")
print(f"Battery Status: {status['data']['battery']}")
```

## 常见错误

- **将 USB 电源插到 Pi 而不是 PiJuice：** 把主 USB 电源线接到 Raspberry Pi 而不是 PiJuice 的 micro-USB/USB-C 端口会绕开充电电路，导致电池无法充电。
- **使用功率不足的 USB 电源适配器：** 廉价手机充电器只能提供 $<2.0\text{A}$ 电流，会使 BQ24160 充电器无法同时为 Pi 供电并给 LiPo 电池充电。

## 备注

- **PiJuice HAT 与 Adafruit PowerBoost 1000C：** PiJuice 包含板载 MCU、RTC、$I^2C$ 遥测、软件守护进程以及适配 Pi 40 引脚 GPIO 排针的外形；PowerBoost 则是独立的升压/充电转接 PCB。
