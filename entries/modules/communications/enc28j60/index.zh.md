## 概述

**ENC28J60** 是 Microchip Technology 生产的独立 10BASE-T 以太网控制器。它提供 28 引脚 IC 形式，或以紧凑的 PCB breakout 模块形式提供，后者配有集成的 HR911105A RJ45 MagJack 连接器（内含隔离磁件和状态 LED），让微控制器可通过 SPI 接口接入有线 LAN 网络。

ENC28J60 集成了完全符合 IEEE 802.3 规范的 MAC（媒体访问控制）层、10 Mbps 物理层收发器（PHY）、可编程硬件数据包过滤以及 8 KB 双端口 RAM 收发缓冲区，是为 Arduino Uno、ESP32、STM32 和 Raspberry Pi Zero 项目添加有线以太网连接的经典硬件方案。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（带 3.3V LDO 的 breakout 模块） |
| **IC 电源电压（`VDD`）** | 3.1 V 至 3.6 V DC（标称 3.3 V） |
| **以太网标准** | IEEE 802.3 10BASE-T（10 Mbps 半双工/全双工） |
| **接口** | SPI（最高 20 MHz） |
| **内部数据包缓冲区** | 8 KB 双端口 SRAM（发送与接收 FIFO） |
| **I/O 容限** | SPI 输入（`CS`、`SCK`、`SI`）可耐 5V |
| **连接器** | 内置隔离变压器和状态 LED 的 RJ45 MagJack |
| **工作电流** | 典型发送 $160\text{ mA}$ / 待机 $2\ \mu\text{A}$ |

## 引脚

```pinout
module
```

标准 10 引脚或 12 引脚双排 0.1"（2.54 mm）breakout 模块排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` / `3.3V` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 接地参考（0 V） |
| 3 | `CS` / `SS` | 数字输入 | 低电平有效 SPI 片选 |
| 4 | `SCK` / `CLK` | 数字输入 | SPI 串行时钟 |
| 5 | `SI` / `MOSI` | 数字输入 | SPI 串行数据输入 |
| 6 | `SO` / `MISO` | 数字输出 | SPI 串行数据输出 |
| 7 | `WOL` | 数字输出 | Wake-On-LAN 信号输出（可选） |
| 8 | `INT` | 数字输出 | 低电平有效中断输出引脚 |
| 9 | `RST` / `RESET`| 数字输入 | 低电平有效硬件复位引脚 |
| 10 | `CLKOUT` | 数字输出 | 可编程时钟输出引脚（默认 6.25 MHz） |

## 规格

| 参数 | 符号 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 3.3V LDO 的电源轨 |
| 发送电流 | $I_{tx}$ | — | 160 | 180 | mA | 10BASE-T 主动发送 |
| 接收电流 | $I_{rx}$ | — | 120 | 140 | mA | 接收以太网数据包 |
| SPI 时钟频率 | $f_{SPI}$ | 0 | 14 | 20 | MHz | SPI 模式 0,0（$CPOL=0, CPHA=0$） |
| SRAM 缓冲存储 | $RAM$ | — | 8192 | — | 字节 | 可配置的 Rx/Tx 缓冲划分 |
| 传输速率 | $Speed$ | — | 10 | — | Mbps | 10BASE-T 以太网 |

## 软件架构与软件 TCP/IP 协议栈

与 WIZnet W5500（芯片内集成了硬件 TCP/IP 协议栈）不同，ENC28J60 仅以硬件方式处理第 1 层（PHY）和第 2 层（MAC）以太网帧：

- **以太网数据包缓冲：** 接收到的以太网帧存储在 8 KB 内部 SRAM 缓冲区中。
- **软件 TCP/IP 协议栈：** 主机微控制器（Arduino/ESP32）必须运行软件 TCP/IP 协议栈——例如 **UIP**、**EtherCard** 或 **EthernetENC**——来处理 IP、ARP、ICMP（ping）、UDP 和 TCP 数据包。

## 接线

| ENC28J60 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` / `3.3V`| | 3.3V / 5V | 3.3V | **需要高达 180 mA 电流** |
| `GND` | | GND | GND | 系统地 |
| `SCK` | | 数字 D13 | GPIO 18 | SPI 时钟 |
| `SO`（MISO） | | 数字 D12 | GPIO 19 | SPI MISO |
| `SI`（MOSI） | | 数字 D11 | GPIO 23 | SPI MOSI |
| `CS`  | | 数字 D10 | GPIO 5 | SPI 片选 |
| `RESET` | | 数字 D8 | GPIO 16 | 硬件复位（可选） |

> [!WARNING]
> 大电流供电风险：
> - ENC28J60 在以太网帧发送期间消耗高达 **180 mA**。将 `VCC` 接到微弱的 3.3V 稳压器引脚（例如旧式 FTDI USB 转串口适配器或早期 Arduino 板上的 3.3V 引脚）会造成电压跌落和连接复位。请始终连接到能够提供 $\ge 250\text{ mA}$ 的大电流 3.3V 电源轨。

## 示例（Arduino `EthernetENC` Web 服务器）

```cpp
#include <SPI.h>
#include <EthernetENC.h>

// MAC address for controller
byte mac[] = { 0xDE, 0xAD, 0xBE, 0xEF, 0xFE, 0xED };
IPAddress ip(192, 168, 1, 177);

EthernetServer server(80);

void setup() {
  Serial.begin(9600);
  
  // Initialize Ethernet with Chip Select pin 10
  Ethernet.init(10);
  Ethernet.begin(mac, ip);

  server.begin();
  Serial.print("ENC28J60 Web Server online at IP: ");
  Serial.println(Ethernet.localIP());
}

void loop() {
  EthernetClient client = server.available();
  if (client) {
    Serial.println("New HTTP client connected");
    boolean currentLineIsBlank = true;

    while (client.connected()) {
      if (client.available()) {
        char c = client.read();
        if (c == '\n' && currentLineIsBlank) {
          // Send HTTP response header
          client.println("HTTP/1.1 200 OK");
          client.println("Content-Type: text/html");
          client.println("Connection: close");
          client.println();
          client.println("<!DOCTYPE HTML>");
          client.println("<html><h1>VoltDocs ENC28J60 Ethernet Server</h1></html>");
          break;
        }
        if (c == '\n') {
          currentLineIsBlank = true;
        } else if (c != '\r') {
          currentLineIsBlank = false;
        }
      }
    }
    delay(1);
    client.stop();
  }
}
```

## 常见错误

- **使用微弱的 3.3V 电源供电：** 模块供电不足会导致网络掉线或无法与网络交换机建立链路。
- **混淆 ENC28J60 和 W5500 库：** ENC28J60 需要使用 `EthernetENC` 或 `EtherCard` 等库；标准的 W5500 `Ethernet.h` 库无法初始化该芯片。

## 备注

- **ENC28J60 与 W5500：** ENC28J60 为 10 Mbps，需要软件 TCP/IP 协议栈；W5500 为 100 Mbps，实现了完整的硬件 TCP/IP 协议栈，可卸载 MCU 的 RAM 负担。
