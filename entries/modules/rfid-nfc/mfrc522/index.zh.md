## 概述

MFRC522 是 NXP Semiconductors 设计的高度集成 13.56 MHz 非接触式通信读卡器/写卡器 IC，最常见于低成本的 **RC522** 转接模块。它完整支持 ISO/IEC 14443 A 协议标准以及 MIFARE 卡系列（包括 MIFARE Mini、1K、4K、Ultralight 和 DESFire）。

该芯片通过高频磁场调制（13.56 MHz）直接驱动板载 PCB 环形天线，无需外部有源驱动电路。它通过电磁感应与附近的被动 RFID 标签和智能卡通信，交换带帧的命令和响应。

主机微控制器主要通过 SPI（最高 10 Mbit/s）与模块通信，底层硅片还支持 I2C（最高 3.4 Mbit/s）和 UART（最高 1228.8 kBd）接口模式。模块内置 64 字节 FIFO 缓冲区、硬件 CRC 引擎和可编程中断功能，可将时序敏感的 RFID 事务从主机 MCU 卸载。

> [!NOTE] NXP 将底层 MFRC522 硅片列为*不推荐用于新设计*；建议的替代系列是 CLRC663 Plus（`CLRC66303HN`）。不过，低成本的 RC522 模块仍广泛用于教学和创客项目。

## 快速参考

| | |
|---|---|
| **工作电压** | 2.5 V – 3.6 V（标称 3.3 V） |
| **逻辑电平** | 3.3 V（不耐 5 V） |
| **接口** | SPI（RC522 模块上的默认接口）、I2C、UART |
| **默认地址** | SPI：低电平有效的片选（`SDA`/`NSS`）；I2C：0x28（可通过 `EA`/`D1`–`D7` 配置） |
| **电流消耗** | 13 mA – 26 mA（工作），10 µA（硬掉电） |
| **关键规格** | 13.56 MHz ISO/IEC 14443 A 与 MIFARE 支持，读取距离约 50 mm |

## 引脚

```pinout
module
```


| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `SDA` / `NSS` / `CS` | 总线 | SPI 片选（低电平有效）/ I2C 数据 / UART 地址输入 |
| 2 | `SCK` | 时钟 | SPI 串行时钟输入 |
| 3 | `MOSI` | 数字 I/O | SPI 主机输出从机输入数据 |
| 4 | `MISO` | 数字 I/O | SPI 主机输入从机输出数据 |
| 5 | `IRQ` | 数字 I/O | 中断请求输出（低电平或高电平有效，可编程；通常不连接） |
| 6 | `GND` | 电源 | 接地（0 V）参考 |
| 7 | `RST` | 数字 I/O | 复位与掉电输入（低电平有效；正常工作时拉高） |
| 8 | `3.3V` | 电源 | 电源输入（2.5 V 至 3.6 V DC） |

> [!TIP] 若要在 HVQFN32 封装中直接集成 IC，引脚 25–31 会在 SPI、I2C 和 UART 模式之间复用，具体取决于复位时锁存的 `I2C` 和 `EA` 逻辑电平。

## 规格

| 参数 | 最小 | 典型 | 最大 | 单位 | 条件 |
|---|---|---|---|---|---|
| 供电电压（`VCC`） | 2.5 | 3.3 | 3.6 | V | 正常工作 |
| 工作电流 | 13 | 20 | 26 | mA | RF 场激活，13.56 MHz |
| 空闲电流 | 10 | 13 | 15 | mA | CommandReg = 空闲模式 |
| 硬掉电电流 | — | 1.0 | 5.0 | µA | `NRSTPD` = 0 V |
| 软掉电电流 | — | 10.0 | — | µA | `CommandReg` 中设置 `PowerDown` 位 |
| 载波频率 | — | 13.56 | — | MHz | 晶振频率 = 27.12 MHz |
| SPI 时钟频率 | 0 | — | 10 | Mbit/s | SPI 模式 |
| 工作温度 | −25 | +25 | +85 | °C | 环境温度 |
| 读取距离 | 0 | 50 | 80 | mm | 取决于天线几何形状和卡片调谐 |

## 通信

- **协议：** SPI 模式 0（CPOL = 0，CPHA = 0），MSB 优先。在 IC 上启用后，还支持 I2C（最高 3.4 Mbit/s）和 UART（最高 1228.8 kBd）。
- **最大时钟：** 10 Mbit/s（SPI）。
- **帧格式：** 每次 SPI 传输由一个地址字节后跟一个或多个数据字节组成：
  - **地址字节格式：**
    - 第 7 位（MSB）：读/写标志（`1` = 读，`0` = 写）。
    - 第 6:1 位：寄存器地址（6 位偏移 `0x00`–`0x3F`）。
    - 第 0 位（LSB）：保留，必须始终为 `0`。
  - **SPI 写帧：** `(Address << 1) & 0x7E` 后跟数据字节。
  - **SPI 读帧：** `(Address << 1) | 0x80` 后跟时钟虚字节以读取响应字节。

## 寄存器映射

| 地址 | 寄存器 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| `0x01` | `CommandReg` | R/W | `0x20` | 启动/停止命令执行和软掉电 |
| `0x02` | `ComIEnReg` | R/W | `0x80` | 通信事件的中断使能控制位 |
| `0x04` | `ComIrqReg` | R/W | `0x14` | 通信中断请求标志 |
| `0x06` | `ErrorReg` | R | `0x00` | 最后执行命令的错误状态标志 |
| `0x07` | `Status1Reg` | R | `0x21` | CRC 和 FIFO 状态标志 |
| `0x08` | `Status2Reg` | R/W | `0x00` | 接收器和加密（MIFARE）状态标志 |
| `0x09` | `FIFODataReg` | R/W | `0x00` | 64 字节 FIFO 缓冲区输入/输出端口 |
| `0x0A` | `FIFOLevelReg` | R/W | `0x00` | FIFO 中当前存储的字节数 |
| `0x0D` | `BitFramingReg` | R/W | `0x00` | 面向位的帧调整（最后几位传输） |
| `0x0E` | `CollReg` | R/W | `0x80` | 首次检测到冲突的位位置 |
| `0x11` | `ModeReg` | R/W | `0x3B` | 通用模式控制（CRC 预设、极性） |
| `0x12` | `TxModeReg` | R/W | `0x00` | 发送器速度和帧设置 |
| `0x13` | `RxModeReg` | R/W | `0x00` | 接收器速度和帧设置 |
| `0x14` | `TxControlReg` | R/W | `0x80` | 控制 RF 输出驱动器 TX1 和 TX2 |
| `0x15` | `TxASKReg` | R/W | `0x00` | 强制 100% ASK 调制 |
| `0x26` | `RFCfgReg` | R/W | `0x48` | 配置接收器增益（`RxGain`） |
| `0x2A` | `TModeReg` | R/W | `0x00` | 定时器预分频高字节和自动定时器控制 |
| `0x2B` | `TPrescalerReg` | R/W | `0x00` | 定时器预分频低字节 |
| `0x2C` | `TReloadRegH` | R/W | `0x00` | 定时器重载值（高字节） |
| `0x2D` | `TReloadRegL` | R/W | `0x00` | 定时器重载值（低字节） |
| `0x37` | `VersionReg` | R | `0x91`/`0x92` | 硅片版本标识（`0x91` = v1.0，`0x92` = v2.0） |

### `0x01` — `CommandReg`

| 位 | 字段 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| 7 | 保留 | R | 0 | 保留 |
| 6 | `PowerDown` | R/W | 0 | 软掉电模式（1 = 掉电，振荡器关闭） |
| 5 | `RcvOff` | R/W | 1 | 模拟接收器状态（1 = 接收器关闭） |
| 3:0 | `Command` | R/W | 0000 | 命令码（`0x00`：空闲，`0x01`：Mem，`0x02`：生成随机 ID，`0x03`：CalcCRC，`0x04`：发送，`0x0C`：收发，`0x0E`：MFAuthent，`0x0F`：软复位） |

### `0x14` — `TxControlReg`

| 位 | 字段 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| 7:2 | 保留 | R/W | 100000 | 保留 |
| 1 | `Tx2RFEn` | R/W | 0 | 启用 TX2 天线输出驱动器（1 = 13.56 MHz 载波开启） |
| 0 | `Tx1RFEn` | R/W | 0 | 启用 TX1 天线输出驱动器（1 = 13.56 MHz 载波开启） |

### `0x26` — `RFCfgReg`

| 位 | 字段 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| 7 | 保留 | R/W | 0 | 保留 |
| 6:4 | `RxGain` | R/W | 100 | 接收器增益系数（`011`：33 dB，`100`：38 dB 默认，`110`：43 dB，`111`：48 dB 最大） |
| 3:0 | 保留 | R/W | 1000 | 保留 |

### `0x37` — `VersionReg`

| 位 | 字段 | 访问 | 复位值 | 说明 |
|---|---|---|---|---|
| 7:4 | `ChipType` | R | 1001 | MFRC522 系列始终为 `0x9` |
| 3:0 | `Version` | R | 0001 / 0010 | 硅片修订版（`0x1` = v1.0 [`0x91`]，`0x2` = v2.0 [`0x92`]） |

## 接线

| 模块（RC522） | → | MCU（例如 Arduino Uno） | 说明 |
|---|---|---|---|
| `3.3V` | | `3.3V` | **切勿连接到 5V 电源！** |
| `RST` | | `D9` | 可配置的复位引脚 |
| `GND` | | `GND` | 公共地 |
| `IRQ` | | — | 不连接（可选中断引脚） |
| `MISO` | | `D12` | SPI 主机输入从机输出 |
| `MOSI` | | `D11` | SPI 主机输出从机输入（若 MCU 为 5V，需经电平转换） |
| `SCK` | | `D13` | SPI 串行时钟（若 MCU 为 5V，需经电平转换） |
| `SDA`（`SS`） | | `D10` | SPI 片选（若 MCU 为 5V，需经电平转换） |

> [!WARNING] **不耐 5 V！** MFRC522 严格工作在 3.3 V 逻辑电平。连接到 5 V 微控制器（如 Arduino Uno 或 Nano）时，请在 `SCK`、`MOSI`、`SDA` 和 `RST` 线上使用有源逻辑电平转换器或电阻分压器（例如 1 kΩ / 2 kΩ）。`MISO` 输出线可以直接连接到 5 V MCU，因为 3.3 V 高电平满足 5 V MCU 的阈值。

## 示例

```cpp
#include <SPI.h>
#include <MFRC522.h>

#define RST_PIN  9
#define SS_PIN   10

MFRC522 mfrc522(SS_PIN, RST_PIN); // Create MFRC522 instance

void setup() {
  Serial.begin(9600);
  while (!Serial);
  
  SPI.begin();           // Init SPI bus
  mfrc522.PCD_Init();    // Init MFRC522 reader
  
  // Verify SPI communication by reading VersionReg
  byte v = mfrc522.PCD_ReadRegister(mfrc522.VersionReg);
  Serial.print(F("MFRC522 Version: 0x"));
  Serial.println(v, HEX);
}

void loop() {
  // Look for new RFID card
  if (!mfrc522.PICC_IsNewCardPresent()) return;
  
  // Select one of the cards
  if (!mfrc522.PICC_ReadCardSerial()) return;
  
  // Print UID to Serial Monitor
  Serial.print(F("Card UID:"));
  for (byte i = 0; i < mfrc522.uid.size; i++) {
    Serial.print(mfrc522.uid.uidByte[i] < 0x10 ? " 0" : " ");
    Serial.print(mfrc522.uid.uidByte[i], HEX);
  }
  Serial.println();
  
  // Halt PICC and stop crypto on PCD
  mfrc522.PICC_HaltA();
  mfrc522.PCD_StopCrypto1();
}
```

## 常见错误

- **读卡器初始化失败（`VersionReg` 返回 `0x00` 或 `0xFF`）：** 检查接线，尤其是 `3.3V` 电源和 `GND`。确认 SPI 引脚分配（`MOSI`、`MISO`、`SCK`、`CS`），并确保电源电压稳定。
- **连接到 Arduino Uno 后模块损坏或行为异常：** 检查逻辑电平。在 `SCK`、`MOSI`、`SDA` 或 `RST` 上直接施加 5 V GPIO 信号可能会使 MFRC522 输入劣化或烧毁。请添加电平转换器。
- **卡片检测距离短（< 10 mm）或不稳定：** 检查天线调谐和接收器增益。确认 `RFCfgReg`（`RxGain`）设置为 `0x48`（38 dB）或 `0x70`（48 dB），并确保 PCB 天线附近没有金属物体或噪声源。
- **使用多个设备时出现 SPI 总线冲突：** 检查 MISO 输出。一些廉价 RC522 克隆模块在 `SDA`/`CS` 为高时无法正确将 `MISO` 置为三态。请添加三态缓冲器或使用专用 SPI 总线。
- **卡片检测后 MIFARE 读写操作失败：** 检查认证流程。MIFARE Classic 卡在访问数据块之前，需要使用 Key A 或 Key B（默认 `0xFF 0xFF 0xFF 0xFF 0xFF 0xFF`）执行 `PCD_Authenticate`。

## 注意事项

- **硅片修订版：** 修订版 1.0（`MFRC52201HN1`，`VersionReg` 返回 `0x91`）与修订版 2.0（`MFRC52202HN1`，`VersionReg` 返回 `0x92`）。修订版 2.0 提高了 RF 接收器稳定性，并修复了设置 `RxMultiple` 时的 CRC 计算问题。
- **NRND 通知：** NXP 将 MFRC522 列为*不推荐用于新设计*。对于新的商业设计，NXP 建议使用 CLRC663 Plus 系列（`CLRC66303HN`）。
