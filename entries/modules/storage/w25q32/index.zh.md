## 概述

**W25Q32**（W25Q32JV / W25Q32FV）是由 Winbond Electronics 制造的 32-Mbit（4 兆字节）非易失性 SPI NOR 串行闪存 IC。它提供 8-pin SOIC 封装或 5-pin DIP 转接模块，可为嵌入式微控制器提供外部数据存储，而无需 SD 卡槽的开销。

W25Q32 支持标准 SPI、Dual-SPI 和 Quad-SPI，时钟频率最高 **104 MHz**（Quad-SPI 模式下传输速率最高 $416\text{ Mbits/sec}$），广泛用于在 ESP32、STM32、RP2040 和 Arduino 板上存储 Web 服务器 HTML 文件、UI 图形资源、固件二进制文件（OTA 更新）、音频采样和文件系统（LittleFS、SPIFFS、FATFS）。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 2.7 V 至 3.6 V DC（标称 3.3 V） |
| **容量** | 32 Mbits（$4,194,304\text{ Bytes} / 4\text{ MB}$） |
| **接口** | 标准 SPI、Dual-SPI、Quad-SPI（模式 0,0 与模式 3,3） |
| **最大 SPI 时钟** | 104 MHz（Dual SPI 等效 208 MHz，Quad SPI 等效 416 MHz） |
| **扇区擦除大小** | 4 KB 均匀扇区（共 $1,024\text{ sectors}$） |
| **块擦除大小** | 32 KB 与 64 KB 块（$64\text{ blocks}$，每块 64KB） |
| **页编程大小** | 每页 256 字节（共 $16,384\text{ pages}$） |
| **耐久性与保存期** | 100,000 次擦写循环 / 20 年数据保存 |
| **工作电流** | $4.0\text{ mA}$ 主动读取 / $1.0\ \mu\text{A}$ 掉电 |

## 引脚定义（8-Pin SOIC 封装与模块排针）

```pinout
module
```

```
             ┌───┴───┐
         /CS ─┤ 1   8├─ VCC
      DO(IO1)─┤ 2   7├─ /HOLD(IO3)
     /WP(IO2)─┤ 3   6├─ CLK
         GND ─┤ 4   5├─ DI(IO0)
             └───────┘
```

| 引脚标识 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `/CS` | 数字输入 | 低电平有效 SPI 片选 |
| 2 | `DO (IO1)` | 数字输出 | SPI 串行数据输出 / Dual 与 Quad I/O 引脚 1 |
| 3 | `/WP (IO2)`| 数字输入 | 低电平有效写保护 / Quad I/O 引脚 2 |
| 4 | `GND` | 电源 | 地参考（0 V） |
| 5 | `DI (IO0)` | 数字输入 | SPI 串行数据输入 / Dual 与 Quad I/O 引脚 0 |
| 6 | `CLK` | 数字输入 | SPI 串行时钟 |
| 7 | `/HOLD (IO3)`| 数字输入| 低电平有效暂停/保持 / Quad I/O 引脚 3 |
| 8 | `VCC` | 电源 | 供电输入（+2.7 V 至 +3.6 V DC） |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 2.7 | 3.3 | 3.6 | V | DC |
| 主动读取电流 | $I_{CC1}$ | — | 4.0 | 10.0 | mA | $f_{CLK} = 50\text{ MHz}$ |
| 编程/擦除电流 | $I_{CC3}$ | — | 15.0 | 25.0 | mA | 页编程或扇区擦除 |
| 掉电电流 | $I_{pd}$ | — | 1.0 | 5.0 | µA | 深度掉电命令（`0xB9`） |
| 页编程时间 | $t_{PP}$ | — | 0.7 | 3.0 | ms | 256 字节页编程 |
| 扇区擦除时间（4KB） | $t_{SE}$ | — | 45 | 400 | ms | 4 KB 扇区擦除 |
| 块擦除时间（64KB） | $t_{BE}$ | — | 150 | 1000 | ms | 64 KB 块擦除 |

## 常用 SPI 命令指令

| 指令名称 | 操作码（十六进制） | 说明 |
|---|---|---|
| 写使能 | `0x06` | 在写入/擦除前设置写使能锁存（WEL）位 |
| 读取状态寄存器-1 | `0x05` | 读取 `BUSY` 标志（位 0）和 `WEL` 标志（位 1） |
| 读取数据 | `0x03` | 从 24 位地址开始读取连续数据字节 |
| 页编程 | `0x02` | 向单个页写入最多 256 字节 |
| 扇区擦除（4KB） | `0x20` | 擦除 4 KB 扇区（将所有位重置为 `0xFF`） |
| 读取 JEDEC ID | `0x9F` | 返回制造商 ID（`0xEF`）和存储类型（`0x4016`） |

> [!IMPORTANT]
> 闪存擦除规则：
> - 在 NOR 闪存中，编程只能将位从 `1` 变为 `0`。要将位从 `0` 改回 `1`，必须执行**扇区擦除（`0x20`）**或**块擦除**，这会将 4 KB 扇区内的所有字节重置为 `0xFF`。

## 接线

| W25Q32 引脚 | → | Arduino（经电平转换） | ESP32 | 说明 |
|---|---|---|---|---|
| `VCC` | | 3.3V 电源轨 | 3.3V | **请勿连接到 5V** |
| `GND` | | GND | GND | 系统地 |
| `/CS` | | Digital D10 | GPIO 5 | SPI 片选 |
| `CLK` | | Digital D13 | GPIO 18 | SPI 时钟 |
| `DI` (MOSI) | | Digital D11 | GPIO 23 | SPI MOSI |
| `DO` (MISO) | | Digital D12 | GPIO 19 | SPI MISO |
| `/WP` 与 `/HOLD`| | 3.3V | 3.3V | 拉高以禁用写保护与保持 |

## 示例（Arduino `Adafruit_SPIFlash` 库）

```cpp
#include <SPI.h>
#include "Adafruit_SPIFlash.h"

// 硬件 SPI，CS 在引脚 5
Adafruit_FlashTransport_SPI flashTransport(5, SPI);
Adafruit_SPIFlash flash(&flashTransport);

void setup() {
  Serial.begin(115200);
  while (!Serial) delay(10);

  Serial.println("W25Q32 SPI Flash Memory Test");

  if (!flash.begin()) {
    Serial.println("Could not find W25Q32 flash chip! Check SPI wiring.");
    while (1);
  }

  Serial.print("Flash chip JEDEC ID: 0x");
  Serial.println(flash.getJEDECID(), HEX);
  Serial.print("Flash size: ");
  Serial.print(flash.size() / 1024 / 1024);
  Serial.println(" MB");
}

void loop() {
  // 读取扇区 0 的前 16 个字节
  uint8_t buffer[16];
  flash.readBuffer(0, buffer, sizeof(buffer));

  Serial.print("First 16 Bytes: ");
  for (int i = 0; i < 16; i++) {
    Serial.print(buffer[i], HEX); Serial.print(" ");
  }
  Serial.println();

  delay(5000);
}
```

## 常见错误

- **将 5V 逻辑直接连接到 SPI 引脚：** W25Q32 严格以 3.3V 逻辑工作。将 5V SPI 线直接连接会损坏 IC。5V 微控制器请使用电平转换器。
- **未先擦除就写入：** 在未擦除的闪存上写入新数据会导致数据损坏，因为 `0` 位在没有 4KB 扇区擦除的情况下无法翻回 `1`。

## 备注

- **Winbond W25Q 系列容量：** W25Q16（16 Mbit / 2 MB）、**W25Q32（32 Mbit / 4 MB）**、W25Q64（64 Mbit / 8 MB）、W25Q128（128 Mbit / 16 MB）。
