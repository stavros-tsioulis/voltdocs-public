## 概述

**Raspberry Pi Sense HAT** 是 Raspberry Pi 基金会制造的官方多传感器扩展板。它最初为国际空间站（ISS）上的 **Astro Pi 任务**开发，可将任意 40 引脚 Raspberry Pi 变成集成的环境与空间科学实验室。

Sense HAT 安装在 40 引脚 GPIO 排针上，集成：
- 由 ATtiny88 微控制器和 LED2472G 恒流驱动器驱动的 **$8 \times 8$ RGB LED 点阵**。
- **5 按键微型方向摇杆**（上、下、左、右、中心按下）。
- **LSM9DS1 9 自由度 IMU**（3 轴加速度计、3 轴陀螺仪、3 轴磁力计）。
- **LPS25H 气压与温度传感器**。
- **HTS221 相对湿度与温度传感器**。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 5.0 V DC（直接由 Pi 40 引脚排针的 5V 电源轨供电） |
| **外形尺寸** | 标准 Raspberry Pi HAT 尺寸（$65 \times 56\text{ mm}$） |
| **显示** | $8 \times 8$ RGB LED 点阵（15 位色深 / 32,768 色） |
| **输入控制** | 5 向方向摇杆（上、下、左、右、确认） |
| **运动检测** | 9 自由度 IMU（LSM9DS1：$\pm 16g$ 加速度、$\pm 2000\text{ dps}$ 陀螺仪、$\pm 16\text{ gauss}$ 磁力计） |
| **环境检测**| 气压 $260\dots 1260\text{ hPa}$（LPS25H）与湿度 $0\dots 100\%$ RH（HTS221） |
| **接口** | $I^2C$ 总线 1（`/dev/i2c-1`） |

## 引脚图

```pinout
module
```

## 板载 IC 与 $I^2C$ 地址

| 功能 | 集成电路 | $I^2C$ 地址 | 说明 |
|---|---|---|---|
| 9 自由度 IMU（加速度与陀螺仪）| STMicroelectronics LSM9DS1 | **`0x6A`** | 3 轴加速度计 + 3 轴陀螺仪 |
| 9 自由度 IMU（磁力计）| STMicroelectronics LSM9DS1 | **`0x1C`** | 3 轴数字磁力计 |
| 气压计与温度 | STMicroelectronics LPS25H | **`0x5C`** | $260\text{--}1260\text{ hPa}$ 气压传感器 |
| 湿度与温度 | STMicroelectronics HTS221 | **`0x5F`** | $0\text{--}100\%$ 相对湿度传感器 |
| LED 点阵与摇杆 | Atmel ATtiny88 MCU | **`0x46`** | 管理 64 个 RGB LED 与摇杆的协处理器 |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{5V}$ | 4.8 | 5.0 | 5.25 | V | 由 Pi 5V 电源轨供电 |
| 工作电流 | $I_{CC}$ | — | 450 | 600 | mA | LED 以 100% 亮度点亮 |
| 气压精度 | $P_{acc}$ | -1.0 | $\pm 0.2$ | +1.0 | hPa | 相对气压精度 |
| 湿度精度 | $H_{acc}$ | -3.5 | $\pm 1.5$ | +3.5 | % RH | 在 $20\%\text{ to }80\%\text{ RH}$ 范围内 |
| 温度精度 | $T_{acc}$ | -0.5 | $\pm 0.2$ | +0.5 | °C | 在 $15^\circ\text{C}\text{ to }40^\circ\text{C}$ 范围内 |
| 摇杆引脚 | — | — | 5 | — | — | 映射到 ATtiny88 寄存器 |

## Python 软件安装与设置

启用 $I^2C$ 并安装官方 Raspberry Pi `sense-hat` Python 库：

```bash
sudo raspi-config # 在 Interface Options 中启用 I2C
sudo apt-get update
sudo apt-get install sense-hat
```

## Python 代码示例

```python
from sense_hat import SenseHat
import time

sense = SenseHat()

# 清空 LED 点阵
sense.clear()

# 显示滚动文字消息
sense.show_message("Astro Pi Online!", scroll_speed=0.05, text_colour=[0, 255, 0])

# 读取环境传感器
temp = sense.get_temperature()
humidity = sense.get_humidity()
pressure = sense.get_pressure()

print(f"Temperature: {temp:.2f} °C")
print(f"Humidity:    {humidity:.2f} % RH")
print(f"Pressure:    {pressure:.2f} hPa")

# 读取 9 自由度 IMU 姿态（偏航、俯仰、横滚）
orientation = sense.get_orientation_degrees()
print(f"Pitch: {orientation['pitch']:.1f}° | Roll: {orientation['roll']:.1f}° | Yaw: {orientation['yaw']:.1f}°")

# 在中心（x=3, y=3）显示红色像素
sense.set_pixel(3, 3, 255, 0, 0)
time.sleep(2)
sense.clear()
```

## 常见错误

- **CPU 自热导致温度偏移：** 由于 Sense HAT 直接位于发热的 Raspberry Pi CPU SoC 上方，Pi CPU 辐射的热量会加热板载 PCB，使温度读数比环境室温**高 $+3^\circ\text{C}$ 至 $+5^\circ\text{C}$**。请使用 GPIO 排线或铜柱抬高 HAT，或在软件中施加 CPU 温度偏移补偿。
- **忘记启用 $I^2C$ 内核模块：** 若 `sense.get_temperature()` 抛出 $I^2C$ 设备错误，请运行 `sudo raspi-config` 并确认 Raspberry Pi OS 内核中已启用 $I^2C$。

## 注释

- **Sense HAT 与 Sense HAT V2：** 初代 Sense HAT 使用 LSM9DS1 + LPS25H；更新版本使用 LSM6DSOX + LIS3MDL + LPS22HB。
