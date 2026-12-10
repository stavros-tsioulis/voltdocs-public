## 概述

**ATM90E32**（ATM90E32AS）是 Microchip Technology（原 Atmel）制造的高性能三相多相模拟前端（AFE）电能计量 IC。它面向电表级电能表、智能光伏逆变器和全屋配电箱电能监测器，集成了 **6 个 16 位 ADC**，可同时测量三相交流电压和三相交流电流。

ATM90E32 在 **6000:1 动态范围**内达到 Class 0.2 精度，可通过 4 线 SPI 总线计算每相的有功功率（W）、无功功率（VAR）、视在功率（VA）、有功电能（kWh）、有效值电压（$V_{RMS}$）、有效值电流（$I_{RMS}$）、电网频率（Hz）、功率因数（PF）、相位角和谐波失真。它广泛用于 ESPHome 多通道电能监测器和 IoTaWatt 硬件。

## 快速参考

| | |
|---|---|
| **工作电压（`VDD`）** | 3.0 V 至 3.6 V DC（标称 3.3 V） |
| **支持的相数** | 三相四线（星形）、三相三线（三角形）或三个单相回路 |
| **ADC 架构** | 6 个独立 16 位 Sigma-Delta ADC（3 路电压 + 3 路电流） |
| **计量精度** | Class 0.2（$\pm 0.2\%$） |
| **动态范围** | 6000 : 1 |
| **接口** | 4 线 SPI（最高 2 MHz） |
| **电流输入** | 支持电流互感器（CT 线圈）或罗氏线圈 |
| **电压输入** | 支持 AC-AC 电压互感器（VT）或电阻分压 |

## 引脚分布（48 引脚 TQFP 封装与 SPI 排针）

```pinout
module
```

SPI 排针与模拟采样引脚：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VDD` | 电源 | 数字核心电源（+3.3 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `CS` / `SS` | 数字输入 | 低电平有效的 SPI 片选 |
| 4 | `SCLK` | 数字输入 | SPI 串行时钟 |
| 5 | `SDI` / `MOSI`| 数字输入 | SPI 数据输入 |
| 6 | `SDO` / `MISO`| 数字输出 | SPI 数据输出 |
| 7 | `IRQ0` / `WARN`| 数字输出 | 低电平有效中断输出（电压跌落 / 过流） |
| 8–10| `VP`, `VN`, `VP2`| 模拟输入 | A、B、C 相电压检测输入（$V_{peak} \le 800\text{ mV}$） |
| 11–16| `I1P`/`I1N`, `I2P`/`I2N`, `I3P`/`I3N`| 模拟输入 | A、B、C 相电流互感器差分输入（$V_{peak} \le 800\text{ mV}$） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{DD}$ | 3.0 | 3.3 | 3.6 | V | DC |
| 工作电源电流 | $I_{DD}$ | — | 13.0 | 18.0 | mA | 全部 6 个 ADC 活动 |
| 有功电能精度 | $E_{act}$ | -0.2% | $\pm 0.1\%$| +0.2%| — | 动态范围 6000:1 |
| 无功电能精度| $E_{react}$| -0.2% | $\pm 0.1\%$| +0.2%| — | 动态范围 6000:1 |
| 电压模拟输入 | $V_{IN\_V}$ | -800 | — | +800 | mV 峰值 | 差分峰值电压 |
| 电流模拟输入 | $V_{IN\_I}$ | -800 | — | +800 | mV 峰值 | 差分峰值电压 |
| SPI 时钟频率 | $f_{SPI}$ | 0 | 1.0 | 2.0 | MHz | SPI 模式 3（$CPOL=1, CPHA=1$） |

## 多相寄存器映射

寄存器是通过 SPI 访问的 16 位字：

| 地址 | 寄存器名称 | 单位 | 说明 |
|---|---|---|---|
| `0xD1` | `UrmsA` | $0.01\text{ V}$ | A 相有效值电压 |
| `0xD2` | `UrmsB` | $0.01\text{ V}$ | B 相有效值电压 |
| `0xD3` | `UrmsC` | $0.01\text{ V}$ | C 相有效值电压 |
| `0xDD` | `IrmsA` | $0.001\text{ A}$ | A 相有效值电流 |
| `0xDE` | `IrmsB` | $0.001\text{ A}$ | B 相有效值电流 |
| `0xDF` | `IrmsC` | $0.001\text{ A}$ | C 相有效值电流 |
| `0xE1` | `PmeanA` | $0.001\text{ W}$ | A 相有功功率 |
| `0xF1` | `PFmeanA` | $0.001$ | A 相功率因数 |

## 接线

| ATM90E32 引脚 | → | ESP32 GPIO | Arduino（3.3V） | 备注 |
|---|---|---|---|---|
| `VDD` | | 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `SCLK`| | GPIO 18 | Digital D13 | SPI 时钟 |
| `SDO` (MISO)| | GPIO 19 | Digital D12 | SPI MISO |
| `SDI` (MOSI)| | GPIO 23 | Digital D11 | SPI MOSI |
| `CS`  | | GPIO 5 | Digital D10 | SPI 片选 |

## 示例（ESPHome 配置片段）

```yaml
sensor:
  - platform: atm90e32
    cs_pin: GPIO5
    phase_a:
      voltage:
        name: "Phase A Voltage"
      current:
        name: "Phase A Current"
      power:
        name: "Phase A Power"
      gain_voltage: 36704
      gain_current: 38532
    phase_b:
      voltage:
        name: "Phase B Voltage"
      current:
        name: "Phase B Current"
      power:
        name: "Phase B Power"
      gain_voltage: 36704
      gain_current: 38532
    phase_c:
      voltage:
        name: "Phase C Voltage"
      current:
        name: "Phase C Current"
      power:
        name: "Phase C Power"
      gain_voltage: 36704
      gain_current: 38532
    frequency:
      name: "Grid Frequency"
```

## 常见错误

- **SPI 模式配置错误：** ATM90E32 要求使用 **SPI 模式 3**（$CPOL=1, CPHA=1$）。设为模式 0 会导致 SPI 寄存器读取数据损坏（`0xFFFF` 或零值）。
- **差分模拟输入峰值超过 $\pm 800\text{ mV}$：** 差分电流/电压输入直接接到内部 16 位 Sigma-Delta ADC。峰值超过 $800\text{ mV}$ 的信号会使 ADC 饱和并导致计算结果失真。请确保 CT 线圈上的负载电阻把电流信号降到 $500\text{ mV}$ RMS 以下。

## 备注

- **ATM90E32 与 ATM90E26 对比：** ATM90E26 是单相（$1\times \text{Voltage}, 2\times \text{Current}$）；ATM90E32 是三相多相（$3\times \text{Voltage}, 3\times \text{Current}$）。
