## 概述

**Pimoroni Explorer HAT Pro** 是一款面向初学者的 Raspberry Pi 多功能扩展板。它可直接插装在 40 引脚 GPIO 排针上，通过增加电机驱动器、模拟传感、5V 缓冲输出、触摸输入和迷你面包板实验区，把 Pi 变成原型开发与机器人工作台。

该 HAT 集成了三颗专用 IC：
1. **Texas Instruments DRV8833：** 双 H 桥电机驱动器，可驱动两个直流电机或一个 4 线步进电机，每通道峰值电流最高 $1.2\text{ A}$。
2. **Texas Instruments ADS1015：** 4 通道 12 位模数转换器（ADC），使 5V 模拟传感器（电位器、光敏传感器、测距传感器）可由 Pi 通过 $I^2C$ 读取。
3. **Microchip CAP1204：** 4 通道电容触摸控制器，驱动 HAT 表面的 4 个触摸焊盘（标号 1、2、3、4）。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 5.0 V DC（由 Pi 40 引脚排针的 5V 引脚供电） |
| **外形规格** | 标准 Raspberry Pi HAT 尺寸（$65 \times 56\text{ mm}$） |
| **电机驱动器** | 双 H 桥（DRV8833），可驱动 2 个直流电机（连续 200 mA / 峰值 1.2 A） |
| **模拟输入** | 4 通道（ADS1015 12 位 ADC，$0\text{ to }5\text{V}$ 输入范围） |
| **5V 缓冲输出** | 4 路 5V 耐压灌电流输出（达林顿阵列，总计最高 $500\text{ mA}$） |
| **触摸输入** | 4 个电容触摸焊盘 + 4 个鳄鱼夹焊盘 |
| **状态 LED** | 4 颗彩色 LED（蓝、绿、黄、红） |
| **实验区** | 预装在 HAT 中央的迷你 170 孔免焊面包板 |

## 板载 IC 与 $I^2C$ 地址

- **ADS1015 ADC：** $I^2C$ 地址 **`0x48`**（读取模拟通道 1、2、3、4）。
- **CAP1204 触摸控制器：** $I^2C$ 地址 **`0x28`**（读取触摸焊盘 1、2、3、4 及鳄鱼夹焊盘）。
- **DRV8833 电机驱动器：** 由 Pi GPIO 引脚直接控制：
  - 电机 1：GPIO 19（`M1+`）与 GPIO 20（`M1-`）
  - 电机 2：GPIO 21（`M2+`）与 GPIO 26（`M2-`）

## 引脚与连接器排针

```pinout
module
```

### 螺钉端子与 0.1" 母排针

| 排针标号 | 功能 | 电压 / 逻辑 | 说明 |
|---|---|---|---|
| `Motor 1` (`+` / `-`)| 电机 1 输出 | 5V PWM | 连接直流电机 1 |
| `Motor 2` (`+` / `-`)| 电机 2 输出 | 5V PWM | 连接直流电机 2 |
| `Analog 1`–`4` | 模拟输入 | 0V 至 5V DC | ADS1015 ADC 输入 1、2、3、4 |
| `Output 1`–`4` | 5V 缓冲输出 | 5V 灌电流（500mA） | 驱动继电器、电磁铁或大电流 LED |
| `Input 1`–`4` | 5V 耐压输入 | 3.3V / 5V 逻辑 | 带下拉电阻的保护型数字输入 |
| `Touch 1`–`4` | 电容触摸 | 触摸感应 | PCB 边缘的电容触摸焊盘 |
| `5V` / `GND` | 电源轨 | 5.0V / 0V | 为外部传感器供电的电源轨 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{5V}$ | 4.8 | 5.0 | 5.25 | V | 由 Pi 5V 电源轨供电 |
| 电机连续电流 | $I_{motor}$ | — | 200 | 500 | mA | 每通道连续负载 |
| 电机峰值电流 | $I_{peak}$ | — | 1200 | 1500 | mA | $<500\text{ ms}$ 堵转电流 |
| 模拟输入电压范围| $V_{analog}$| 0.0 | — | 5.0 | V | 5V 保护输入 |
| ADC 分辨率 | $Res_{ADC}$ | — | 12 | — | bits | ADS1015（$1\text{ mV}$ LSB） |
| 输出灌电流总计 | $I_{out\_total}$| — | — | 500 | mA | 4 路输出合计 |

## Python 软件安装与架构

Pimoroni 提供官方 Python 库（`explorerhat`）：

```bash
sudo apt-get update
sudo apt-get install python3-pip
sudo pip3 install explorerhat
```

## Python 代码示例

```python
import explorerhat
import time

print("Explorer HAT Pro Test Script")

# 点亮状态 LED
explorerhat.light.blue.on()
explorerhat.light.green.on()

# 读取 5V 模拟输入通道 1
analog_val = explorerhat.analog.one.read()
print(f"Analog Channel 1 Voltage: {analog_val:.2f} V")

# 以 80% 速度正转直流电机 1 两秒
print("Running Motor 1 forward...")
explorerhat.motor.one.forwards(80)
time.sleep(2)
explorerhat.motor.one.stop()

# 定义电容触摸回调函数
def touch_callback(channel, event):
    print(f"Touch pad {channel} was {event}!")
    explorerhat.light.red.toggle()

# 为触摸焊盘 1 注册回调
explorerhat.touch.one.pressed(touch_callback)

print("Touch pads active. Press Ctrl+C to exit.")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    explorerhat.light.off()
    explorerhat.motor.stop()
```

## 常见错误

- **连接高压电机（$>5\text{V}$）：** Explorer HAT 的电机驱动器直接由 Raspberry Pi 的 5V 电源总线供电。不要连接需要 $>5\text{V}$ 或 $>1.2\text{ A}$ 的电机，电流过大会导致 Raspberry Pi 欠压复位。
- **忘记为外部传感器共地：** 使用外部电源为外部传感器供电时，务必把外部 `GND` 接到 Explorer HAT 排针的 `GND` 引脚。

## 备注

- **Explorer HAT 与 Explorer HAT Pro：** Pro 版本增加了 DRV8833 双电机驱动器、4 路 5V 耐压模拟输入和 4 路 5V 缓冲输出；标准非 Pro 版本没有电机控制和模拟输入。
