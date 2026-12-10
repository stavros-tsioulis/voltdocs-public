## 概述

**VL53L1X** 是 STMicroelectronics 的第二代 FlightSense 飞行时间（ToF）激光测距传感器。它在早期的 VL53L0X（测距上限 2 米）基础上大幅改进，将最大绝对距离测量扩展至 **4.0 米（4000 mm）**，同时可在高达 **50 Hz** 的采样率下工作。

VL53L1X 配备 **940 nm VCSEL（垂直腔面发射激光器）** 1 类发射器、集成的单光子雪崩二极管（SPAD）检测阵列以及可编程的**感兴趣区域（ROI）**控制（允许用户将 $27^\circ$ 视场角缩小至 $16^\circ$，或创建多区域空间手势网格），可通过 $I^2C$（**`0x29`**）输出毫米级精度的距离读数。

## 快速参考

| | |
|---|---|
| **工作电压（`VIN`）** | 3.3 V 至 5.0 V DC（含 3.3V LDO 稳压器的转接模块） |
| **IC 供电电压（`AVDD`）**| 2.6 V 至 3.5 V DC（标称 3.3 V） |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x29`（可通过软件编程为任意 7 位地址） |
| **距离范围** | $40\text{ mm}$ 至 $4000\text{ mm}$（$4\text{ meters}$） |
| **测距距离模式** | 短距（$0\dots 1.3\text{m}$）、中距（$0\dots 3.0\text{m}$）、长距（$0\dots 4.0\text{m}$） |
| **激光发射器** | $940\text{ nm}$ VCSEL（1 类人眼安全激光） |
| **完整视场角（FOV）** | $27^\circ$（可通过 ROI 阵列缩小至 $16^\circ$） |
| **最大测距速度** | 最高 50 Hz（20 ms 时间预算） |
| **控制引脚** | `XSHUT`（低电平有效关断 / 地址复位引脚） |

## 引脚定义

```pinout module
```

转接模块排针与 Qwiic / STEMMA QT 连接器：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 供电输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `XSHUT`| 数字输入 | 低电平有效关断输入（拉低以硬件复位 / I2C 重新寻址） |
| 6 | `GPIO1`| 数字输出 | 低电平有效中断输出（新数据采样就绪） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{VIN}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 主动测距电流 | $I_{CC}$ | — | 20 | 32 | mA | 50 Hz 主动测距 |
| 关断电流 | $I_{sd}$ | — | 5.0 | 15.0 | µA | `XSHUT` 接 GND |
| 短距离范围 | $Dist_{short}$| 40 | — | 1300 | mm | 抗强环境光 |
| 长距离范围 | $Dist_{long}$ | 40 | — | 4000 | mm | 暗室 / 低环境光 |
| 距离精度（短距）| $Acc_{short}$| -20 | $\pm 5$ | +20 | mm | 在 0 至 1300 mm 范围内 |

## 短距离与长距离测距模式

- **短距离模式（$0\text{ -- }1.3\text{ m}$）：** 可抵抗户外最高 200,000 Lux 的强烈阳光干扰。
- **中距离模式（$0\text{ -- }3.0\text{ m}$）：** 室内/室外平衡模式。
- **长距离模式（$0\text{ -- }4.0\text{ m}$）：** 在室内照明或黑暗环境下可实现最大 4 米量程。

## 接线

| VL53L1X 引脚 | → | Arduino / MCU | ESP32 | 说明 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `XSHUT`| | Digital D4 | GPIO 16 | 可选关断 / 重新寻址引脚 |

## 示例（Pololu VL53L1X 库）

```cpp
#include <Wire.h>
#include <VL53L1X.h>

VL53L1X sensor;

void setup() {
  Serial.begin(115200);
  Wire.begin();
  Wire.setClock(400000); // 400 kHz 快速 I2C

  sensor.setTimeout(500);
  if (!sensor.init()) {
    Serial.println("Failed to detect VL53L1X sensor! Check I2C wiring.");
    while (1);
  }

  // 使用长距离模式和 50ms 时间预算
  sensor.setDistanceMode(VL53L1X::Long);
  sensor.setMeasurementTimingBudget(50000);
  sensor.startContinuous(50);
}

void loop() {
  uint16_t distance_mm = sensor.read();

  if (sensor.timeoutOccurred()) {
    Serial.println("VL53L1X Read Timeout!");
  } else {
    Serial.print("Distance: "); Serial.print(distance_mm); Serial.println(" mm");
  }
}
```

## 常见错误

- **保留镜头上的保护贴膜：** VL53L1X 转接模块在光学孔径上贴有极薄的黄/橙色保护膜。未撕下该膜会持续得到 $10\text{ mm}$ 的错误测距读数。
- **混用 VL53L0X 与 VL53L1X 库：** 虽然两款芯片的默认 $I^2C$ 地址都是 `0x29`，但 VL53L1X 的内部寄存器映射与 VL53L0X 完全不同。请使用专用的 `VL53L1X` 库。

## 备注

- **VL53L1X 与 VL53L0X 与 VL53L5CX：** VL53L0X（2m 量程单区域）；**VL53L1X（4m 量程单区域，支持 ROI 定制）**；VL53L5CX（8x8 多区域 64 像素 ToF 矩阵）。
