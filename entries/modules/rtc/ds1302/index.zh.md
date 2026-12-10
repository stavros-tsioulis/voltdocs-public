## 概述

**DS1302** 是 Maxim Integrated（Analog Devices）制造的经典涓流充电实时时钟（RTC）芯片。它出现在廉价的 Elegoo、SunFounder 和 Keyes Arduino 入门套件中，被做成紧凑的 5 引脚转接模块，板上带有 $32.768\text{ kHz}$ 音叉晶振和 CR2032 纽扣电池座。

DS1302 通过简单的**三线同步串行接口（`CE`、`I/O`、`SCLK`）**通信，维护完整的 BCD 计时寄存器（秒、分、时、日、月、星期，以及带闰年补偿（至 2100 年）的年份），并提供 **31 字节电池后备静态 RAM**。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC2`）** | 2.0 V 至 5.5 V DC（标称 3.3 V 或 5.0 V） |
| **主备份电压（`VCC1`）**| 2.0 V 至 5.5 V DC（CR2032 3V 纽扣电池） |
| **接口** | 三线串行接口（`CE` / `RST`、`I/O` / `DAT`、`SCLK` / `CLK`） |
| **晶振频率** | $32.768\text{ kHz}$ |
| **备份功耗** | $V_{CC1} = 2.0\text{V}$ 时 $< 0.3\ \mu\text{A}$ |
| **静态 RAM** | 31 字节电池后备 SRAM，用于存放用户数据 |
| **计时格式** | BCD（秒、分、12/24 小时、日、月、星期、年） |
| **涓流充电器** | 软件可选的充电二极管与电阻网络，用于可充电电池 |

## 引脚分布

```pinout
module
```

转接模块的 5 引脚 0.1"（2.54 mm）排针：

```
        ┌───────────────────────────────┐
        │  [DS1302 IC]  [32.768kHz]     │
        │  [CR2032 Coin Cell Holder]    │
        └─┬─────┬─────┬─────┬─────┬─────┘
         VCC   GND   CLK   DAT   RST
          1     2     3     4     5
```

| 引脚 | 模块丝印 | 名称 | 类型 | 说明 |
|---|---|---|---|---|
| 1 | `VCC` | `VCC2` | 电源 | 主系统电源输入（+2.0 V 至 +5.5 V DC） |
| 2 | `GND` | `GND` | 电源 | 接地参考（0 V） |
| 3 | `CLK` | `SCLK` | 数字输入 | 串行时钟输入引脚 |
| 4 | `DAT` | `I/O` | 数字输入 / 输出 | 双向串行数据线 |
| 5 | `RST` | `CE` | 数字输入 | 高电平有效的片选 / 复位控制线 |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 主电源电压 | $V_{CC2}$ | 2.0 | 3.3 / 5.0 | 5.5 | V | 系统工作电源 |
| 备份电池电压 | $V_{CC1}$ | 2.0 | 3.0 | 3.5 | V | CR2032 纽扣电池输入 |
| 工作电源电流 | $I_{CC2}$ | — | 0.3 | 1.0 | mA | SPI 串行数据传输进行中 |
| 备份电流 | $I_{CC1}$ | — | 0.3 | 1.0 | µA | 主电源关闭，$V_{CC1}=3.0\text{V}$ |
| 时钟传输速度 | $f_{SCLK}$| 0 | — | 2.0 | MHz | $V_{CC2} = 5.0\text{V}$ 时 |
| 内部 SRAM | $RAM$ | — | 31 | — | 字节 | 电池后备非易失 RAM |

## 三线串行时序协议

- **片选（`CE` / `RST`）：** 开始串行传输前先将 `CE` 拉高。将 `CE` 拉低即结束一次事务。
- **时钟（`SCLK`）：** `I/O` 上的输入数据位在 **`SCLK` 的上升沿**被采样；`I/O` 上的输出数据位在 **`SCLK` 的下降沿**变化。
- **数据（`I/O`）：** 先发送的字节是命令字节（$R/\bar{W}$ 位、寄存器地址，以及为高电平的魔法位 7）。

```
 Command Byte Read:  [ 1 | A6 | A5 | A4 | A3 | A2 | A1 | R/W=1 ]
 Command Byte Write: [ 1 | A6 | A5 | A4 | A3 | A2 | A1 | R/W=0 ]
```

## 接线

| DS1302 引脚 | → | Arduino Uno | ESP32 | 备注 |
|---|---|---|---|---|
| `VCC` | | 5V / 3.3V | 3.3V | 电源轨 |
| `GND` | | GND | GND | 系统地 |
| `CLK` | | Digital D6 | GPIO 18 | `SCLK` 时钟线 |
| `DAT` | | Digital D7 | GPIO 19 | `I/O` 双向数据线 |
| `RST` | | Digital D8 | GPIO 5 | `CE` 高电平有效片选 |

## 示例（Arduino `RtcByMakuna` 库）

```cpp
#include <ThreeWire.h>  
#include <RtcDS1302.h>

// 引脚：DAT (IO)、CLK (SCLK)、RST (CE)
ThreeWire myWire(7, 6, 8); 
RtcDS1302<ThreeWire> Rtc(myWire);

void setup() {
  Serial.begin(115200);
  Rtc.Begin();

  if (!Rtc.IsDateTimeValid()) {
    Serial.println("RTC lost confidence in the DateTime!");
    // 设置编译时间
    RtcDateTime compiled = RtcDateTime(__DATE__, __TIME__);
    Rtc.SetDateTime(compiled);
  }

  if (Rtc.GetIsWriteProtected()) {
    Rtc.SetIsWriteProtected(false);
  }

  if (!Rtc.GetIsRunning()) {
    Rtc.SetIsRunning(true);
  }
}

void loop() {
  RtcDateTime now = Rtc.GetDateTime();

  char datestring[20];
  snprintf_P(datestring, 
             countof(datestring),
             PSTR("%02u/%02u/%04u %02u:%02u:%02u"),
             now.Month(), now.Day(), now.Year(),
             now.Hour(), now.Minute(), now.Second());

  Serial.println(datestring);
  delay(1000);
}
```

## 常见错误

- **对主用 CR2032 锂电池开启涓流充电器：** DS1302 内含软件可选的涓流充电电路。**使用标准不可充电 CR2032 电池时切勿开启涓流充电器**，因为对不可充电锂电池充电会导致纽扣电池鼓胀并有爆炸危险。
- **把三线串行与 SPI 或 $I^2C$ 混淆：** DS1302 使用自定义的三线协议，片选 `CE` 高电平有效。标准硬件 SPI 库或 $I^2C$ 扫描工具无法与 DS1302 通信。

## 备注

- **DS1302 与 DS1307、DS3231 对比：** DS1302 使用三线串行接口；DS1307 使用 $I^2C$；DS3231 内置 TCXO 晶振，精度可达 $\pm 2\text{ ppm}$。
