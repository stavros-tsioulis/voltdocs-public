## 概述

**MicroSD 卡模块**是一款基于 SPI 的转接板，用于将标准 MicroSD（SDSC）和 MicroSDHC 存储卡与 5 V 或 3.3 V 微控制器连接。由于原生 SD 卡仅以 3.3 V 逻辑工作，且突发写入时电流可达 200 mA，该模块包含板载 3.3 V 低压差（LDO）线性稳压器（如 AMS1117-3.3）和四路缓冲电平转换 IC（如 74LVC125A 或 74HC4050）。

它是基于 Arduino、ESP32 和 Raspberry Pi 平台构建的 DIY 数据记录项目、气象站、飞行记录仪和音频播放系统的标准配置。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 4.5 V 至 5.5 V（或直接使用 3.3 V） |
| **逻辑电平** | 3.3 V 与 5 V 兼容（板载电平转换） |
| **接口** | SPI 模式 0（$CPOL=0, CPHA=0$） |
| **支持的卡类型** | MicroSD（$\le 2\text{ GB}$）、MicroSDHC（$\le 32\text{ GB}$） |
| **文件系统格式** | FAT16 / FAT32 |
| **峰值电流消耗** | 写入操作期间约 100 mA 至 200 mA |

## 引脚定义

```pinout
module
```

模块提供标准 6-pin 0.1"（2.54 mm）弯针或直针排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `GND` | 电源 | 地（0 V） |
| 2 | `VCC` | 电源 | 供电输入（+4.5 V 至 +5.5 V DC） |
| 3 | `MISO` | 输出 | 主机输入从机输出 —— 从卡到 MCU 的 SPI 数据线 |
| 4 | `MOSI` | 输入 | 主机输出从机输入 —— 从 MCU 到卡的 SPI 数据线 |
| 5 | `SCK` | 输入 | 串行时钟 —— 由 MCU 驱动的 SPI 时钟信号 |
| 6 | `CS` | 输入 | 片选 —— 低电平有效的 SPI 从机选择信号 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 4.5 | 5.0 | 5.5 | V | 经板载稳压器供电 |
| 逻辑输入高电平 | $V_{IH}$ | 2.0 | 3.3 / 5.0 | 5.5 | V | `MOSI`、`SCK`、`CS` 引脚 |
| 逻辑输入低电平 | $V_{IL}$ | -0.5 | 0 | 0.8 | V | `MOSI`、`SCK`、`CS` 引脚 |
| 工作电流（空闲） | $I_{idle}$ | — | 0.2 | 2.0 | mA | 待机模式 |
| 工作电流（写入） | $I_{write}$ | — | 80 | 200 | mA | 峰值突发写入电流 |
| SPI 时钟速度 | $f_{SCK}$ | — | 4 | 25 | MHz | 取决于微控制器 |
| 工作温度 | $T_{opr}$ | -20 | — | 70 | °C | 环境温度 |

## 通信与协议

该模块通过标准 4 线 **SPI** 通信（模式 0：时钟高电平有效，数据在上升沿采样）。

1. **卡初始化：** 主机 MCU 在 `CS` 保持高电平的情况下向 `SCK` 发送 80 个以上时钟脉冲，强制 SD 卡进入 SPI 模式，随后发送软件复位命令 `CMD0`。
2. **SPI 电平转换：** 来自 MCU 的 5 V 逻辑信号（`MOSI`、`SCK`、`CS`）经板载 74LVC125 电平转换器降至 3.3 V。`MISO` 输出线驱动 3.3 V 逻辑，5 V TTL 微控制器能正确将其识别为高电平（Arduino Uno 的 `V_IH_min` = 3.0 V）。

## 接线

| 模块引脚 | → | Arduino Uno | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 5V | 5V / 3.3V | 连接 5 V 电源轨以供给板载稳压器 |
| `GND` | | GND | GND | 共用系统地 |
| `MISO` | | D12 | GPIO 19 | 硬件 SPI MISO 引脚 |
| `MOSI` | | D11 | GPIO 23 | 硬件 SPI MOSI 引脚 |
| `SCK` | | D13 | GPIO 18 | 硬件 SPI 时钟引脚 |
| `CS` | | D4（或 D10） | GPIO 5 | 可配置的片选引脚 |

> [!WARNING]
> 廉价电阻分压克隆板的危险：
> - 一些低成本克隆板用廉价的无源电阻分压器（$1\text{ k}\Omega / 2.2\text{ k}\Omega$）替代电平转换 IC。电阻分压器会在 4 MHz 以上频率时使 SPI 时钟边沿失真，导致文件随机损坏和卡初始化失败（`SD initialization failed`）。
> - 请确保你的模块使用有源 IC 缓冲器（74LVC125 / 74HC4050）。

## 示例

```cpp
#include <SPI.h>
#include <SD.h>

const int chipSelect = 4;

void setup() {
  Serial.begin(9600);
  while (!Serial) { ; }

  Serial.print("Initializing SD card...");
  if (!SD.begin(chipSelect)) {
    Serial.println("Initialization failed!");
    return;
  }
  Serial.println("Initialization done.");

  File dataFile = SD.open("datalog.txt", FILE_WRITE);
  if (dataFile) {
    dataFile.println("Timestamp,Temperature_C");
    dataFile.println("1000,24.5");
    dataFile.close();
    Serial.println("Data written to datalog.txt");
  } else {
    Serial.println("Error opening datalog.txt");
  }
}

void loop() {
  // 主执行循环
}
```

## 常见错误

- **将 $>32\text{ GB}$ 的卡格式化为 exFAT：** 8 位 MCU 上的 MicroSD 卡库（如标准 Arduino `SD.h`）仅支持 FAT16 和 FAT32 文件系统。以 exFAT 格式化的 MicroSDXC 卡（$>32\text{ GB}$）无法初始化。
- **使用较弱的 3.3 V 电源轨供电：** MicroSD 卡在写入操作期间电流可达 200 mA。用低电流的 3.3 V MCU 引脚（如较旧的 FTDI 转接器或限制为 50 mA 的 Nano 3.3 V 引脚）为 `VCC` 供电会导致欠压复位。
- **在共享 SPI 总线上未处理 `CS`：** 当与显示屏或传感器（如以太网扩展板、OLED）共享 SPI 总线时，请确保所有 `CS` 引脚都有上拉电阻，以便非活动器件释放 `MISO` 线。

## 备注

- **MicroSD 与 MicroSDHC：** MicroSDHC 卡（$4\text{ GB}$ 至 $32\text{ GB}$）使用块寻址（512 字节块）而非字节寻址。
