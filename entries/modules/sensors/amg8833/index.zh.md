## 概述

**AMG8833** 是 Panasonic 以 *Grid-EYE* 品牌制造的 64 像素（$8 \times 8$）MEMS 热电堆红外阵列传感器。与单点非接触式红外测温仪（如 MLX90614）不同，AMG8833 相当于一台低分辨率热像仪，通过 $I^2C$ 以最高 10 Hz 的帧率输出 64 个独立温度读数组成的矩阵。

AMG8833 的 $60^\circ$ 视场可测量 **$0^\circ\text{C}$ 至 $80^\circ\text{C}$** 的表面温度，能够检测人体存在、运动方向、热点和热梯度。它广泛用于 DIY 热像仪、智能家居人员占用检测、暖通空调控制和机器人热跟踪。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带板上稳压器的模块） |
| **IC 供电电压（`VDD`）** | 3.0 V 至 3.6 V DC（标称 3.3 V） |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x69`（Adafruit 模块上 `ADDR` 引脚为高 / 悬空） |
| **备用 $I^2C$ 地址** | `0x68`（`ADDR` 引脚接 `GND` 为低） |
| **像素阵列** | 64 像素（$8 \times 8$ 网格） |
| **温度范围** | $0^\circ\text{C}$ 至 $+80^\circ\text{C}$（精度 $\pm 2.5^\circ\text{C}$） |
| **视场角（FOV）** | 水平 $60^\circ$ $\times$ 垂直 $60^\circ$ |
| **帧率** | 1 Hz 或 10 Hz |
| **工作电流** | 活动 4.5 mA / 待机 0.2 mA |

## 引脚分布

```pinout
module
```

标准 6 引脚 0.1"（2.54 mm）排针或 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `INT` | 数字输出 | 低电平有效中断输出（温度超阈值时触发） |
| 6 | `ADDR` | 数字输入 | $I^2C$ 地址选择（低 = `0x68`，高 = `0x69`） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | DC |
| 工作电源电流 | $I_{CC}$ | — | 4.5 | 7.0 | mA | 10 FPS 连续采集 |
| 待机电流 | $I_{sb}$ | — | 0.2 | 0.8 | mA | 待机模式 |
| 目标温度范围 | $T_{target}$ | 0 | — | 80 | °C | 被测表面温度 |
| 温度精度 | $T_{acc}$ | -2.5 | $\pm 2.5$ | +2.5 | °C | 在 $0^\circ\text{C}$–$80^\circ\text{C}$ 范围内 |
| 温度分辨率 | $T_{res}$ | — | 0.25 | — | °C | 12 位输出（每 LSB $0.25^\circ\text{C}$） |
| 帧率 | $FPS$ | 1 | 10 | 10 | Hz | 通过 `FPSC` 寄存器选择 |
| 热敏电阻范围 | $T_{therm}$ | -20 | — | 80 | °C | 板上 IC 参考热敏电阻 |

## 像素布局与数据寄存器

64 个热像素排列成 $8 \times 8$ 矩阵。像素数据寄存器从地址 **`0x80`** 到 **`0xFF`**（每像素 2 字节，12 位二进制补码格式）：

- 像素 1：`0x80`（低字节）、`0x81`（高字节）
- 像素 2：`0x82`（低字节）、`0x83`（高字节）
- ...
- 像素 64：`0xFE`（低字节）、`0xFF`（高字节）

$$\text{Temperature } (^\circ\text{C}) = \text{Raw 12-bit Signed Integer} \times 0.25^\circ\text{C}$$

## 接线

| AMG8833 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 板上稳压器转换为 3.3V |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `INT` | | Digital D2 | GPIO 4 | 中断引脚（可选） |

## 示例

```cpp
#include <Wire.h>
#include <Adafruit_AMG88xx.h>

Adafruit_AMG88xx amg;

float pixels[AMG88xx_PIXEL_ARRAY_SIZE];

void setup() {
  Serial.begin(115200);
  Serial.println(F("AMG8833 thermal camera test"));

  bool status = amg.begin(0x69); // 默认地址 0x69
  if (!status) {
    Serial.println("Could not find a valid AMG8833 sensor, check wiring!");
    while (1);
  }
  Serial.println("AMG8833 initialized.");
}

void loop() {
  // 把所有 64 个热像素读入数组
  amg.readPixels(pixels);

  Serial.println("--- 8x8 Thermal Frame (°C) ---");
  for (int i = 1; i <= AMG88xx_PIXEL_ARRAY_SIZE; i++) {
    Serial.print(pixels[i - 1], 1);
    Serial.print("\t");
    if (i % 8 == 0) Serial.println();
  }
  Serial.println();

  delay(1000);
}
```

## 常见错误

- **期待高分辨率光学图像：** AMG8833 是 $8 \times 8$ 网格（共 64 像素）。要得到平滑的热图像，需要在软件中做双三次插值（例如在代码里上采样到 $24 \times 24$ 或 $32 \times 32$）。
- **测量超过 $80^\circ\text{C}$ 的温度：** 温度超过 $80^\circ\text{C}$ 会使传感器输出寄存器饱和。
- **忽略热稳定预热：** 上电后应给传感器 30 秒时间，让内部硅片温度稳定下来。

## 备注

- **AMG8833 与 MLX90640 对比：** AMG8833 是 $8 \times 8$（64 像素，分辨率 $0.25^\circ\text{C}$）；MLX90640 是 $32 \times 24$（768 像素）。对于基本的人员存在检测，AMG8833 更简单也更便宜。
