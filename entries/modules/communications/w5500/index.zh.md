## 概述

**W5500** 是 WIZnet 生产的硬连线 TCP/IP 嵌入式以太网控制器。它通过 80 MHz 高速 SPI 总线通信，将完整的网络协议处理（TCP、UDP、IPv4、ICMP、ARP、IGMP 和 PPPoE）卸载到专用的硅硬件中。

与仅在 MCU RAM 中运行软件 TCP/IP 协议栈的 MAC/PHY 控制器（如 ENC28J60）不同，W5500 集成了 **8 个独立的硬件 socket** 和 **32 KB 内部 TX/RX 数据包缓冲区**。它使资源受限的微控制器（如 Arduino、ESP32、STM32 和 RP2040）能够以极小的 MCU 开销维持稳定的 100BASE-TX 以太网连接。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（模块含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 2.97 V 至 3.63 V DC（标称 3.3 V） |
| **以太网标准** | 10Base-T / 100Base-TX（自动协商半双工/全双工） |
| **硬件 TCP/IP 协议栈** | TCP、UDP、ICMP、IPv4、ARP、IGMP、PPPoE |
| **硬件 socket** | 8 个独立同时工作的 socket |
| **内部缓冲存储** | 32 KB 内部 SRAM（在 8 个 socket 间分配） |
| **接口** | 高速 SPI（最高 80 MHz，SPI 模式 0 和模式 3） |
| **I/O 容限** | SPI 引脚（`CS`、`SCLK`、`MOSI`、`MISO`）可耐 5V |

## 引脚

```pinout
module
```

标准 10 引脚 0.1"（2.54 mm）breakout 模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` / `3V3` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `MISO` / `SO` | 数字输出 | SPI 主机输入从机输出 |
| 4 | `MOSI` / `SI` | 数字输入 | SPI 主机输出从机输入 |
| 5 | `SCLK` / `CLK` | 数字输入 | SPI 串行时钟输入（最高 80 MHz） |
| 6 | `SCS` / `CS`  | 数字输入 | 低电平有效 SPI 片选 |
| 7 | `RST` / `RSTn` | 数字输入 | 低电平有效硬件复位引脚 |
| 8 | `INT` / `INTn` | 数字输出 | 低电平有效中断输出（在 socket 事件时触发） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 发送电流 | $I_{tx}$ | — | 132 | 160 | mA | 100BASE-TX 主动发送 |
| 待机电流 | $I_{sb}$ | — | 13 | 20 | mA | 掉电模式 |
| SPI 时钟速度 | $f_{SPI}$ | 0 | 33 | 80 | MHz | 快速 SPI 总线操作 |
| 自动协商 | — | 10/100 | — | — | Mbps | 10Base-T / 100Base-TX |
| 工作温度 | $T_{opr}$ | -40 | — | 85 | °C | 工业温度额定值 |

## 硬件 socket 与缓冲区分配

32 KB 内部 SRAM 在 8 个硬件 socket（Socket 0 至 7）之间动态共享。每个 socket 的 TX 和 RX 均可配置为 **1 KB、2 KB、4 KB、8 KB 或 16 KB** 的缓冲区大小：

- **默认分配：** 全部 8 个 socket 各 2 KB TX + 2 KB RX（$8 \times 4\text{ KB} = 32\text{ KB}$）。
- **单 socket 高吞吐分配：** Socket 0 使用 16 KB TX + 16 KB RX（$32\text{ KB}$ 专用于单个 socket 以获得最大吞吐量）。

## 接线

| W5500 引脚 | → | Arduino Uno | ESP32 | Raspberry Pi Pico | 备注 |
|---|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 3.3V | 连接到 3.3V 电源轨 |
| `GND` | | GND | GND | GND | 共用地 |
| `SCLK`| | 数字 D13 | GPIO 18 | GP18（SPI0 SCK） | SPI 时钟 |
| `MISO`| | 数字 D12 | GPIO 19 | GP16（SPI0 RX） | SPI MISO |
| `MOSI`| | 数字 D11 | GPIO 23 | GP19（SPI0 TX） | SPI MOSI |
| `SCS` | | 数字 D10 | GPIO 5 | GP17（SPI0 CS） | 低电平有效 CS |
| `RST` | | 数字 D9 | GPIO 16 | GP20 | 硬件复位 |

## 示例（Arduino 官方 `Ethernet.h` 库）

```cpp
#include <SPI.h>
#include <Ethernet.h>

// MAC address for controller
byte mac[] = { 0xDE, 0xAD, 0xBE, 0xEF, 0xFE, 0xED };

EthernetServer server(80);

void setup() {
  Serial.begin(115200);
  while (!Serial);

  // Initialize W5500 Chip Select pin (Digital D10)
  Ethernet.init(10);

  Serial.println("Connecting to network via DHCP...");
  if (Ethernet.begin(mac) == 0) {
    Serial.println("Failed to configure Ethernet using DHCP");
    while (1);
  }

  server.begin();
  Serial.print("W5500 Web Server online at IP: ");
  Serial.println(Ethernet.localIP());
}

void loop() {
  EthernetClient client = server.available();
  if (client) {
    Serial.println("New client connected");
    boolean currentLineIsBlank = true;

    while (client.connected()) {
      if (client.available()) {
        char c = client.read();
        if (c == '\n' && currentLineIsBlank) {
          // Send HTTP 200 OK header
          client.println("HTTP/1.1 200 OK");
          client.println("Content-Type: text/html");
          client.println("Connection: close");
          client.println();
          client.println("<!DOCTYPE HTML><html><h1>VoltDocs W5500 Ethernet Online!</h1></html>");
          break;
        }
        if (c == '\n') currentLineIsBlank = true;
        else if (c != '\r') currentLineIsBlank = false;
      }
    }
    delay(1);
    client.stop();
  }
}
```

## 常见错误

- **使用过慢的 SPI 速度：** W5500 支持最高 80 MHz SPI。以缓慢的默认速度（1 MHz）运行 SPI 会成为网络吞吐量的瓶颈。请在微控制器上将 SPI 时钟设为 14–33 MHz。
- **忘记硬件复位线：** 如果 `RST` 悬空，上电时的杂散噪声可能锁死 W5500 内部状态机。请将 `RST` 连接到数字 GPIO 引脚，或用 $10\text{ k}\Omega$ 电阻上拉到 3.3V。

## 备注

- **W5500 与 W5100 与 ENC28J60：** W5500 具有 8 个 socket、32KB RAM、80MHz SPI 和 100Mbps 速度；W5100 有 4 个 socket、16KB RAM 且 SPI 较慢；ENC28J60 没有硬件 TCP/IP 协议栈。
