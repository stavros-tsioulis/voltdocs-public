## 概述

**MLX90640** 是由 Melexis 制造的 768 像素（$32 \times 24$）远红外（FIR）热电堆热成像相机传感器阵列。它采用 4 引脚 TO-39 金属封装，可将视野内物体发出的红外辐射转换为实时 2D 热图。

MLX90640 可非接触测量 **$-40^\circ\text{C}$ 至 $+300^\circ\text{C}$** 的表面温度，目标精度为 **$\pm 1.0^\circ\text{C}$**，提供两种 FOV 镜头选项：
- **MLX90640-BAB：** $55^\circ \times 35^\circ$ 窄视野（长焦镜头）。
- **MLX90640-BAA：** $110^\circ \times 75^\circ$ 宽视野（广角镜头）。

MLX90640 通过 $I^2C$（默认 **`0x33`**）通信，速度最高达 **1.0 MHz（Fast-Mode Plus）**，支持从 $0.5\text{ Hz}$ 至 $64\text{ Hz}$ 的可编程帧刷新率。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 稳压器的扩展板模块） |
| **IC 电源电压（`VDD`）** | 3.0 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$ Fast-Mode Plus（最高 1.0 MHz） |
| **默认 $I^2C$ 地址** | `0x33` |
| **热阵列分辨率** | 768 像素（$32 \text{ Columns} \times 24 \text{ Rows}$） |
| **物体温度范围** | $-40^\circ\text{C}\text{ to }+300^\circ\text{C}$ |
| **FOV 镜头变体** | BAB：$55^\circ \times 35^\circ$ / BAA：$110^\circ \times 75^\circ$ |
| **可编程刷新率**| 0.5 Hz、1 Hz、2 Hz、4 Hz、8 Hz、16 Hz、32 Hz、64 Hz |
| **活动电流** | 连续采样 $23.0\text{ mA}$ |

## 引脚图（TO-39 金属封装与扩展板排针）

```pinout module
```

```
        ┌───────────────────┐
        │  [TO-39 Metal Can]│
        │   (Infrared Lens) │
        └─┬───┬───┬───┬─────┘
         VIN GND SCL SDA
          1   2   3   4
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟（最高 1 MHz） |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 活动电源电流 | $I_{CC}$ | — | 23.0 | 28.0 | mA | 连续采样状态 |
| 目标温度精度 | $T_{acc}$ | -1.0 | $\pm 1.0$ | +1.0 | °C | 在 $0^\circ\text{C} \dots 100^\circ\text{C}$ 范围内 |
| 噪声等效温差（NETD）| $NETD$ | — | 0.1 | 0.25 | K | $1\text{ Hz}$ 刷新率下 |
| 存储 EEPROM 大小 | $EEPROM$| — | 832 | — | Words | 片上工厂校准矩阵 |

## 热帧刷新与 $I^2C$ 带宽要求

每帧需要通过 $I^2C$ 读取 **832 个字（1,664 字节）**的 RAM 遥测数据，并执行复杂的工厂 EEPROM 校准计算（Stefan-Boltzmann 辐射方程）。

- 在 $f_{SCL} = 100\text{ kHz}$ 下，可达到的最高帧率为 $\sim 0.5\text{ Hz}$ 至 $1\text{ Hz}$。
- 在 $f_{SCL} = 400\text{ kHz}$ / $1.0\text{ MHz}$ 下，32 位 MCU（ESP32、Teensy 4.0）上可实现 **8 Hz 至 16 Hz** 的帧率。

## 接线

| MLX90640 引脚 | → | ESP32 | Teensy 4.0 | 备注 |
|---|---|---|---|---|
| `VIN` | | 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | GPIO 22 | Pin 19 (SCL0) | **需要 400kHz/1MHz $I^2C$ 时钟** |
| `SDA` | | GPIO 21 | Pin 18 (SDA0) | $I^2C$ 数据 |

> [!IMPORTANT]
> MCU 的 RAM 内存要求：
> 处理 MLX90640 EEPROM 校准矩阵和像素计算需要 **$>20\text{ KB}$ 的动态 RAM**。传统的 8 位微控制器（如仅有 2KB SRAM 的 Arduino ATmega328P）无法运行 MLX90640 驱动库。请使用 32 位 ARM 或 ESP32 微控制器。

## 示例（Adafruit_MLX90640 库）

```cpp
#include <Wire.h>
#include <Adafruit_MLX90640.h>

Adafruit_MLX90640 mlx;
float frame[768]; // 32x24 热像素网格的缓冲区

void setup() {
  Serial.begin(115200);
  Wire.begin();
  Wire.setClock(400000); // 将 I2C 时钟设为 400 kHz

  Serial.println("Adafruit MLX90640 Thermal Camera Test");

  if (!mlx.begin(MLX90640_I2CADDR_DEFAULT, &Wire)) {
    Serial.println("MLX90640 not found! Check I2C wiring.");
    while (1);
  }

  mlx.setMode(MLX90640_CHESS);
  mlx.setResolution(MLX90640_ADC_18BIT);
  mlx.setRefreshRate(MLX90640_2_HZ); // 2 Hz 刷新率
}

void loop() {
  if (mlx.getFrame(frame) == 0) {
    // 打印中心像素温度（第 12 行，第 16 列）
    float centerTemp = frame[12 * 32 + 16];

    Serial.print("Center Target Temp: ");
    Serial.print(centerTemp);
    Serial.println(" °C");
  }

  delay(500);
}
```

## 常见错误

- **尝试在 8 位 Arduino 板上运行：** MLX90640 API 需要大型浮点缓冲区和繁重的矩阵运算。请使用 32 位微控制器。
- **使用 100 kHz 标准 $I^2C$ 速度：** 在 100 kHz 下工作会导致帧缓冲读取每帧停顿超过 200 ms。请在代码中将 $I^2C$ 总线时钟提高到 400 kHz 或 1 MHz（`Wire.setClock(400000)`）。

## 备注

- **MLX90640 与 AMG8833、MLX90614 对比：** MLX90640 提供 768 像素（$32 \times 24$ 热图像）；AMG8833 提供 64 像素（$8 \times 8$ Grid-EYE）；MLX90614 是单像素温度计。
