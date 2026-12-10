## 概述

**PA1010D** 是由 GlobalTop 制造、并由 Adafruit 在 STEMMA QT 扩展板上推广的超紧凑 99 通道多 GNSS（GPS、GLONASS、GALILEO、QZSS）接收模块。它尺寸仅 $12\text{ mm} \times 12\text{ mm}$，集成了高灵敏度 MediaTek MTK3333 GNSS 芯片组和内部陶瓷贴片天线。

与仅通过 UART 通信的传统 GPS 模块（如 NEO-6M）不同，PA1010D 同时支持标准 **TTL UART（9,600 bps）**和 **$I^2C$（`0x10`）**，使没有空闲硬件串口的微控制器也能轻松读取 NMEA-0183 GPS 语句。借助 $-165\text{ dBm}$ 的跟踪灵敏度和最高 10 Hz 的定位更新率，它非常适合紧凑的可穿戴追踪器、无人机遥测和高空气球载荷。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.3 V 至 5.0 V DC（扩展板包含 3.3V LDO 稳压器） |
| **IC 电源电压（`VDD`）** | 3.0 V 至 4.3 V DC（标称 3.3 V） |
| **接口** | $I^2C$（默认地址 `0x10`）与 TTL UART（默认 9,600 bps） |
| **通道数** | 99 个搜索 / 33 个跟踪通道（MTK3333 芯片组） |
| **支持的星座** | GPS、GLONASS、GALILEO、QZSS、SBAS（WAAS/EGNOS/MSAS） |
| **跟踪灵敏度** | $-165\text{ dBm}$ |
| **水平定位精度**| 2.5 米 CEP |
| **更新率** | 默认 1 Hz（可配置至 10 Hz） |
| **天线** | 集成 $10 \times 10\text{ mm}$ 陶瓷贴片天线 |

## 引脚图

```pinout
module
```

STEMMA QT / Qwiic 4 引脚连接器与 0.1" 排针：

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VIN` | 电源 | 电源输入（+3.3 V 至 +5.0 V DC） |
| 2 | `GND` | 电源 | 地参考（0 V） |
| 3 | `SCL` / `RX` | 数字输入 | $I^2C$ 串行时钟 / UART 接收输入 |
| 4 | `SDA` / `TX` | 数字输出 | $I^2C$ 串行数据 / UART 发送输出 |
| 5 | `PPS` | 数字输出 | 每秒脉冲精密时间同步输出（1 Hz 脉冲） |
| 6 | `RST` | 数字输入 | 低电平有效硬件复位引脚 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 电源电压（模块） | $V_{CC}$ | 3.3 | 3.3 / 5.0 | 5.5 | V | 带 LDO 的电源轨 |
| 跟踪电流 | $I_{track}$ | — | 25 | 30 | mA | 捕获与跟踪 |
| 待机电流 | $I_{sb}$ | — | 30 | — | µA | 备用电池模式 |
| 冷启动时间 | $t_{cold}$ | — | 35 | 45 | s | 开阔天空初次锁定 |
| 热启动时间 | $t_{hot}$ | — | 1 | 2 | s | 带 RTC 备用的温重启 |
| 高度限制 | $Alt_{max}$| — | 18000 | 50000 | m | 高空气球模式 |
| 速度限制 | $Vel_{max}$| — | 515 | — | m/s | 最大速度 |

## $I^2C$ NMEA 数据流协议

当通过 $I^2C$（`0x10`）连接时，PA1010D 会持续输出标准 ASCII **NMEA-0183 语句**（`$GPRMC`、`$GPGGA`、`$GPGSA`、`$GPGSV`）：

- 从地址 `0x10` 读取会返回可用的 NMEA 字符。
- 如果没有新数据就绪，模块会返回 `0x0A`（`\n` 换行）。

```
$GPRMC,123519.00,A,4807.038,N,01131.000,E,022.4,084.4,230326,003.1,W*6A
$GPGGA,123519.00,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47
```

## 接线

| PA1010D 引脚 | → | Arduino / MCU | ESP32 | 备注 |
|---|---|---|---|---|
| `VIN` | | 5V / 3.3V | 3.3V | 模块包含 3.3V LDO |
| `GND` | | GND | GND | 系统地 |
| `SCL` | | A5 | GPIO 22 | $I^2C$ 时钟 |
| `SDA` | | A4 | GPIO 21 | $I^2C$ 数据 |
| `PPS` | | 数字 D2 | GPIO 4 | 用于精确授时的可选 1 Hz 脉冲 |

## 示例（通过 $I^2C$ 使用 Arduino Adafruit_GPS）

```cpp
#include <Adafruit_GPS.h>

// 初始化 I2C GPS 实例
Adafruit_GPS GPS(&Wire);

void setup() {
  Serial.begin(115200);
  while (!Serial) delay(10);

  Serial.println("Adafruit PA1010D I2C GPS Test");

  // 0x10 是 PA1010D 的默认 I2C 地址
  GPS.begin(0x10);

  // 请求 RMC 和 GGA NMEA 语句以及 1 Hz 更新率
  GPS.sendCommand(PMTK_SET_NMEA_OUTPUT_RMCGGA);
  GPS.sendCommand(PMTK_SET_NMEA_UPDATE_1HZ);

  delay(1000);
}

void loop() {
  // 从 I2C 总线读取 NMEA 数据
  char c = GPS.read();
  if (GPS.newNMEAreceived()) {
    if (!GPS.parse(GPS.lastNMEA())) return;

    if (GPS.fix) {
      Serial.print("Location: ");
      Serial.print(GPS.latitudeDegrees, 4); Serial.print(", ");
      Serial.print(GPS.longitudeDegrees, 4);
      Serial.print(" | Altitude: "); Serial.print(GPS.altitude); Serial.println(" m");
    } else {
      Serial.println("Searching for satellite lock...");
    }
  }
}
```

## 常见错误

- **在室内测试：** GPS 信号（1575.42 MHz）无法穿透混凝土天花板或金属屋顶。首次卫星捕获务必在晴朗天空的户外进行测试。
- **遮挡陶瓷贴片天线：** 请水平安装 PA1010D 板，使方形陶瓷贴片天线朝向**天空上方**。请勿用铜屏蔽罩或电池遮盖。

## 备注

- **PA1010D 与 Ultimate GPS（MTK3339）对比：** PA1010D 体积显著更小（$12 \times 12\text{ mm}$ 对比 $16 \times 16\text{ mm}$），除 GPS 外还支持 GLONASS，并内置 $I^2C$ 支持。
