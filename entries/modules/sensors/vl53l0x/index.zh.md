## 概述

**VL53L0X** 是 STMicroelectronics 以其 *FlightSense* 商标制造的第二代飞行时间（ToF）激光测距模块。与传统的红外三角测距传感器或超声波测距仪不同，VL53L0X 测量的是发射光子从物体反射并返回单光子雪崩二极管（SPAD）阵列所需的精确时间。

VL53L0X 配备不可见的 940 nm 垂直腔面发射激光器（VCSEL）发射器，可测量最远 **2.0 米**（$2000\text{ mm}$）的绝对距离，精度达毫米级，且完全不受目标颜色、表面反射率或环境光照条件影响。它是微型相扑机器人、无人机高度检测、手势识别和避障的首选距离传感器。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（板载 LDO 的转接板） |
| **IC 供电电压（`VDD`）** | 2.6 V 至 3.5 V DC（标称 2.8 V） |
| **接口** | $I^2C$（快速模式，最高 400 kHz） |
| **默认 $I^2C$ 地址** | `0x29`（可在运行时通过软件编程） |
| **测距距离** | 30 mm 至 2000 mm（标准模式下最高 1200 mm） |
| **发射器波长** | 940 nm VCSEL（1 类人眼安全激光） |
| **电流消耗** | 20 mA 主动测距 / $5\ \mu\text{A}$ 待机 |
| **视场角（FoV）** | 25° 锥形视场 |

## 引脚定义

```pinout
module
```

标准 6-pin 0.1"（2.54 mm）转接模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | 供电输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `SCL` | 数字输入 | $I^2C$ 串行时钟 |
| 4 | `SDA` | 数字输入 / 输出 | $I^2C$ 串行数据 |
| 5 | `GPIO1` / `INT` | 数字输出 | 可编程中断输出引脚（1.8V 至 2.8V 逻辑） |
| 6 | `XSHUT` / `SHDN` | 数字输入 | 低电平有效关断输入（拉低以禁用 IC） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源输入 |
| 工作电源电流 | $I_{CC}$ | 10 | 19 | 40 | mA | 主动测距状态 |
| 待机电流 | $I_{sb}$ | — | 5 | 10 | µA | `XSHUT` 保持低电平 |
| 测距距离（室内） | $D_{in}$ | 30 | — | 2000 | mm | 白色目标，88% 反射率 |
| 测距距离（室外） | $D_{out}$ | 30 | — | 800 | mm | 强环境阳光（$20\text{ kLux}$） |
| 测距精度 | $D_{acc}$ | -3% | $\pm 3\%$ | +3% | — | 黑暗 / 室内环境 |
| VCSEL 发射峰值 | $\lambda_{peak}$ | 930 | 940 | 950 | nm | 不可见 1 类激光 |
| 测量时间预算 | $t_{budget}$ | 20 | 33 | 200 | ms | 可配置折中 |

## 多传感器 $I^2C$ 地址配置

VL53L0X 使用固定的硬件上电 $I^2C$ 地址 **`0x29`**。要将多个 VL53L0X 传感器连接到同一条 $I^2C$ 总线：

1. 将每个 VL53L0X 传感器的 `XSHUT` 引脚连接到微控制器上各自独立的 GPIO 引脚。
2. 启动时将所有 `XSHUT` 引脚保持低电平，使所有传感器进入硬件关断状态。
3. 将 1 号传感器的 `XSHUT` 引脚拉高使其启动。
4. 发送 $I^2C$ 软件命令重新分配 1 号传感器的地址（例如改为 `0x30`）。
5. 将 2 号传感器的 `XSHUT` 引脚拉高，并将其地址重新分配为 `0x31`。对每个传感器重复此过程。

## 接线

| VL53L0X 引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V | 3.3V | 板载稳压器转换为 2.8V |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `XSHUT` | | Digital Pin D4 | GPIO 16 | 内部上拉至 2.8V；拉低以关断 |
| `GPIO1` | | 未使用 | 未使用 | 中断输出（可选） |

> [!WARNING]
> 保护膜提示：
> - 新的 VL53L0X 转接模块在光学孔径窗口上贴有**橙色或黄色保护塑料膜**。
> - 若保留该保护膜，激光会被散射回 SPAD 阵列，导致持续出现 0–50 mm 的错误读数。**测试前请撕下保护膜！**

## 示例

```cpp
#include <Wire.h>
#include "Adafruit_VL53L0X.h"

Adafruit_VL53L0X lox = Adafruit_VL53L0X();

void setup() {
  Serial.begin(115200);
  while (!Serial) { delay(1); }

  Serial.println("Initializing VL53L0X ToF sensor...");
  if (!lox.begin()) {
    Serial.println("Failed to boot VL53L0X! Check wiring/protective film.");
    while (1);
  }
  Serial.println("VL53L0X online.");
}

void loop() {
  VL53L0X_RangingMeasurementData_t measure;
  
  lox.rangingTest(&measure, false); // 传入 'true' 以获取调试数据

  if (measure.RangeStatus != 4) {  // 状态 4 = 超出量程
    Serial.print("Distance: ");
    Serial.print(measure.RangeMilliMeter);
    Serial.println(" mm");
  } else {
    Serial.println("Out of range (>2000 mm)");
  }

  delay(100);
}
```

## 常见错误

- **保留光学保护膜：** 因内部反射，会持续得到 20–50 mm 的读数。
- **使用多个传感器时忘记处理 `XSHUT` 状态：** 重启 MCU 会将所有 VL53L0X 传感器重置回默认的 `0x29` 地址，导致 $I^2C$ 通信中断，直到重新依次初始化。
- **在强烈环境阳光下超量程：** 直射阳光含有强烈的 940 nm 红外辐射，会使 SPAD 检测器饱和，将最大量程降低至约 800 mm。

## 备注

- **VL53L0X 与 HC-SR04：** 与超声波传感器不同，VL53L0X 没有最小盲区（可从 30 mm 一直读到 0 mm），完全静音，且不受柔软吸声织物或倾斜表面影响。
