## 概述

**PZEM-004T**（具体为 Version 3.0）是由 Peacefair 制造的单相交流电能监测模块。为实现安全、非侵入式的交流功率测量，它将板载 SD2004/V9881 计量 IC 与电流互感器（CT）线圈——闭芯式或开芯/分芯式变压器——配合使用，计算六个电气参数：电压、电流、有功功率、累计电能消耗、电网频率和功率因数。

该模块内置光耦，可在高压市电交流（$80\text{V}$ 至 $260\text{V}$）与低压 5 V TTL UART 通信线之间提供**电气隔离**。它通过 UART 使用标准 Modbus-RTU 串行协议（9,600 bps），因此被广泛用于 ESPHome、Home Assistant 和 Arduino 全屋电能监测项目。

## 快速参考

| | |
|---|---|
| **市电交流电压范围** | 80 V 至 260 V AC（50 Hz / 60 Hz） |
| **最大交流电流** | 100 A（配 100A 外部 CT 线圈）或 10 A（内部分流器） |
| **有功功率范围** | 0 W 至 23,000 W（$23\text{ kW}$） |
| **电能累加器** | 0 kWh 至 99,999 kWh |
| **接口** | 光耦隔离 5 V TTL UART（9,600 bps，Modbus-RTU） |
| **测量精度** | 1.0 级（$\pm 1.0\%$） |
| **安全隔离** | 市电交流与 UART 排针之间采用光耦隔离 |

## 端子与连接块

```pinout
module
```

### 高压市电端子（螺钉端子排）

| 引脚 | 信号 | 说明 |
|---|---|---|
| `N` | 交流零线 | 连接市电零线（$80\text{V}$ 至 $260\text{V}$ AC） |
| `L` | 交流火线 | 连接市电火线 |
| `CT1` | 电流互感器 (+) | 连接外部 CT 互感器引线 1 |
| `CT2` | 电流互感器 (-) | 连接外部 CT 互感器引线 2 |

### 低压控制排针（4-pin 0.1" 排针）

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` | 电源 | UART 光耦的电源输入（+5.0 V DC） |
| 2 | `RX` | 数字输入 | UART 接收数据引脚（连接 MCU TX） |
| 3 | `TX` | 数字输出 | UART 发送数据引脚（连接 MCU RX） |
| 4 | `GND` | 电源 | 低压地参考（0 V） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 交流电压范围 | $V_{AC}$ | 80.0 | 120 / 230 | 260.0 | V RMS | 45 Hz–65 Hz |
| 交流电流范围 | $I_{AC}$ | 0.01 | — | 100.0 | A RMS | 100A CT 互感器 |
| 有功功率范围 | $P_{active}$ | 0.0 | — | 23000 | W | 分辨率 0.1 W |
| 功率因数范围 | $PF$ | 0.00 | — | 1.00 | — | 分辨率 0.01 |
| 电网频率 | $f_{grid}$ | 45.0 | 50.0 / 60.0| 65.0 | Hz | 分辨率 0.1 Hz |
| UART 波特率 | $Baud$ | — | 9600 | — | bps | 8 位数据位，1 位停止位，无校验 |
| 隔离电压 | $V_{iso}$ | 2000 | — | — | V AC | 光耦额定值 |

## Modbus-RTU 协议概述

PZEM-004T v3.0 在 9,600 波特串行链路上使用 Modbus-RTU。默认 Modbus 从机地址为 `0x01`（可在 `0x01` 至 `0xF8` 范围内编程）。

- **读取输入寄存器：** 发送 `0x01 0x04 0x00 0x00 0x00 0x0A [CRC16]`。
- **响应负载（10 个寄存器 / 20 字节）：**
  - 电压（2 字节，$/10 \to \text{Volts}$）
  - 电流（4 字节，$/1000 \to \text{Amperes}$）
  - 功率（4 字节，$/10 \to \text{Watts}$）
  - 电能（4 字节，$/1 \to \text{Watt-hours}$）
  - 频率（2 字节，$/10 \to \text{Hz}$）
  - 功率因数（2 字节，$/100 \to \text{PF}$）

## 接线

| PZEM-004T 引脚 | → | ESP32 | Arduino（SoftwareSerial） | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V | 5V | 为 TTL 光耦供电 |
| `GND` | | GND | GND | 系统地 |
| `TX`  | | GPIO 16 (RX2) | Digital D10 (Software RX) | 5V 逻辑输出 |
| `RX`  | | GPIO 17 (TX2) | Digital D11 (Software TX) | 5V 逻辑输入 |

> [!WARNING]
> 高压安全隐患：
> - 螺钉端子排上带有致命的 **110V/230V 市电交流电压**。
> - 只允许将**一根**载流导体（火线或零线其中之一）穿过电流互感器（CT）线圈的孔。若同时把火线和零线穿过 CT，磁场会相互抵消，电流读数将变为 0.00 A。

## 示例

```cpp
#include <PZEM004Tv30.h>

// 软件串口或硬件串口（例如 ESP32 上的 Serial2）
PZEM004Tv30 pzem(Serial2, 16, 17); // RX=16, TX=17

void setup() {
  Serial.begin(115200);
}

void loop() {
  float voltage = pzem.voltage();
  float current = pzem.current();
  float power   = pzem.power();
  float energy  = pzem.energy();
  float pf      = pzem.pf();

  if (!isnan(voltage)) {
    Serial.print("Voltage: "); Serial.print(voltage); Serial.println(" V");
    Serial.print("Current: "); Serial.print(current); Serial.println(" A");
    Serial.print("Power: ");   Serial.print(power);   Serial.println(" W");
    Serial.print("Energy: ");  Serial.print(energy);  Serial.println(" kWh");
    Serial.print("PF: ");      Serial.println(pf);
  } else {
    Serial.println("Error reading PZEM-004T!");
  }

  delay(2000);
}
```

## 常见错误

- **将火线和零线同时穿过 CT 线圈：** 净磁通量为零；电流读数只会是 0.00 A。
- **混淆 v1.0 与 v3.0 模块：** 旧版 PZEM-004T v1.0 在 9,600 波特下使用自定义 ASCII 协议。Version 3.0 使用 Modbus-RTU 命令。现代软件库（ESPHome `pzemac`）要求使用 v3.0。
- **忘记为 4-pin 排针提供 `VCC`：** UART 光耦由 4-pin 排针的 `VCC`/`GND` 供电。`VCC` 不上电会导致串行数据传输无法进行。

## 备注

- **分芯式与实芯式 CT：** 分芯式 CT 型号带有可弹开的铰链，可在不断开市电回路的情况下直接安装在现有房屋线路上。
