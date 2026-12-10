## 概述

**ESP8266EX** 是由 Espressif Systems 制造的开创性 32 位 Wi-Fi 片上系统（SoC）。它引发了低成本 Wi-Fi IoT 革命，集成了运行于 **$80\text{ MHz} \dots 160\text{ MHz}$** 的 **32 位 Tensilica L106 微控制器**内核、完整的 $802.11\text{b/g/n}$ Wi-Fi 无线电、功率放大器、低噪声接收放大器、收发开关以及 TCP/IP 协议栈。

ESP8266EX 既以裸片形式出现在 QFN-32 封装中，也被封装在 **ESP-01**、**ESP-12F**、**NodeMCU** 和 **Wemos D1 Mini** 模块板上；它可将微控制器连接到互联网，也可作为独立的宿主 MCU，通过 Arduino IDE、MicroPython 或 ESPHome 编程。

## 快速参考

| | |
|---|---|
| **CPU 架构** | 32 位 Tensilica L106 32 位 RISC 内核（$80\text{ MHz} \dots 160\text{ MHz}$） |
| **Wi-Fi 标准** | $802.11\text{ b/g/n}$（$2.4\text{ GHz} \dots 2.5\text{ GHz}$） |
| **发射输出功率** | $+20\text{ dBm}$（802.11b 模式）/ $+17\text{ dBm}$（802.11g） |
| **工作电压（`VDD`）** | 2.5 V 至 3.6 V DC（标称 3.3 V） |
| **存储架构** | $160\text{ KB}$ 内部 SRAM（$80\text{ KB}$ 用户 RAM）、外部 SPI Flash（$1\text{MB} \dots 16\text{MB}$） |
| **休眠功耗** | $< 10\ \mu\text{A}$（深度休眠模式） |
| **ADC 通道** | 10 位 ADC 通道（芯片原始输入 $0\text{V} \dots 1.0\text{V}$） |
| **封装** | 32 引脚 QFN（$5 \times 5\text{ mm}$）/ ESP-12F 模块 |

## 引脚排列（ESP-12F 模块）

下图显示 Ai-Thinker ESP-12F 的 16 个侧边引脚（俯视图）。该模块还有六个连接到板载 SPI Flash 的焊盘；这些 Flash 信号应留给模块硬件处理。引脚编号与功能遵循 [Ai-Thinker ESP-12F 规格书](https://docs.ai-thinker.com/_media/esp8266/docs/esp-12f_product_specification_en.pdf)。

```pinout
module
```

| 引脚 | 信号 | 功能 |
|---|---|---|
| 1 | `RST` | 复位引脚（低电平有效，正常工作时拉高） |
| 2 | `ADC` | 10 位 ADC 通道 A0（最大 0V 至 1.0V） |
| 3 | `EN / CH_PD` | 芯片使能（高电平有效，通过 10k 电阻拉高才能运行） |
| 4 | `GPIO16` | GPIO 16 / 深度休眠唤醒引脚（连接到 RST 可实现自动唤醒） |
| 5 | `GPIO14` | GPIO 14 / HSPI_CLK |
| 6 | `GPIO12` | GPIO 12 / HSPI_MISO |
| 7 | `GPIO13` | GPIO 13 / HSPI_MOSI / UART0 CTS |
| 8 | `VCC` | 主电源电压（3.0V 至 3.6V DC，标称 3.3V） |
| 9 | `GND` | 接地参考（0 V） |
| 10 | `GPIO15` | GPIO 15 / HSPI_CS / 启动配置引脚（必须拉低才能启动） |
| 11 | `GPIO2` | GPIO 2 / UART1 TX / 启动配置引脚（必须拉高才能启动） |
| 12 | `GPIO0` | GPIO 0 / 启动配置引脚（低电平 = 烧录模式，高电平 = 正常启动） |
| 13 | `GPIO4` | GPIO 4 / I2C SDA |
| 14 | `GPIO5` | GPIO 5 / I2C SCL |
| 15 | `RXD0` | GPIO 3 / UART0 RXD |
| 16 | `TXD0` | GPIO 1 / UART0 TXD |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压 | $V_{DD}$ | 2.5 | 3.3 | 3.6 | V | DC 供电 |
| 发射电流（802.11b +20dBm）| $I_{TX}$ | — | 170 | 220 | mA | 连续射频发射 |
| 接收电流 | $I_{RX}$ | — | 50 | 56 | mA | 连续射频接收 |
| 深度休眠电流 | $I_{sleep}$| — | 10 | 20 | µA | RTC 定时器激活 |
| 待机电流 | $I_{stby}$| — | 0.9 | 1.2 | mA | 轻度休眠模式 |

## 启动模式引脚选择表

为使 ESP8266EX 能从 SPI Flash 正确启动，上电时必须将特定的 GPIO 启动引脚拉高或拉低：

| 启动模式 | `GPIO15` | `GPIO0` | `GPIO2` |
|---|---|---|---|
| **UART 烧录（下载代码）** | 低电平（GND） | **低电平（GND）** | 高电平（3.3V） |
| **正常 Flash 启动（执行代码）**| 低电平（GND） | **高电平（3.3V）**| 高电平（3.3V） |
| **SDIO 启动** | 高电平（3.3V） | 任意 | 任意 |

> [!IMPORTANT]
> ESP8266 芯片使能（`EN` / `CH_PD`）：
> 引脚 `EN`（`CH_PD`）必须通过 $10\ \text{k}\Omega$ 电阻拉**高至 3.3V**，芯片才能上电。让 `EN` 悬空会使芯片保持在关断模式。

## 示例（Arduino ESP8266 Wi-Fi 站点扫描器）

```cpp
#include <ESP8266WiFi.h>

void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
  WiFi.disconnect();
  delay(100);

  Serial.println("ESP8266EX Wi-Fi Network Scanner");
}

void loop() {
  Serial.println("Scanning Wi-Fi networks...");
  int n = WiFi.scanNetworks();

  if (n == 0) {
    Serial.println("No networks found.");
  } else {
    Serial.print(n); Serial.println(" networks found:");
    for (int i = 0; i < n; ++i) {
      Serial.print(i + 1); Serial.print(": ");
      Serial.print(WiFi.SSID(i)); Serial.print(" (");
      Serial.print(WiFi.RSSI(i)); Serial.println(" dBm)");
    }
  }

  delay(5000);
}
```

## 常见错误

- **从 Arduino 的 3.3V 引脚取电：** ESP8266EX 在 Wi-Fi 发射尖峰期间需要高达 **$220\text{ mA} \dots 300\text{ mA}$ 的持续电流**。较老的 Arduino Uno 板载 3.3V 稳压器只能提供 $50\text{ mA}$，会导致欠压复位循环。请使用专用的 3.3V 500mA LDO（如 AMS1117-3.3）供电。
- **向 GPIO 引脚施加 5.0V 电压：** ESP8266EX 不耐 5V。将 5V 信号直接连接到 GPIO 引脚会逐渐劣化并损坏芯片。请使用电阻分压器或双向电平转换器。

## 备注

- **ESP8266EX 与 ESP32 对比：** ESP8266EX 为单核 80MHz，支持 2.4GHz Wi-Fi；ESP32 为双核 240MHz，支持 Wi-Fi + 蓝牙 LE。
