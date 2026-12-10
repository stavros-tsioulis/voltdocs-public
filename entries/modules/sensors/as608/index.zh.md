## 概述

**AS608**（以及关系密切的 ZFM-20 / FPM10A 系列）是广泛用于生物识别安防系统、智能门锁和考勤记录器的光学指纹读取模块。它集成了光学玻璃棱镜、内部蓝色照明 LED、高分辨率 CMOS 图像传感器，以及带板载非易失闪存的专用 Synochip DSP 图像处理 ASIC。

AS608 可在内部闪存中存储多达 **300 个指纹模板**，并在板上完成指纹特征提取、1:N 模板匹配和模板管理。它通过简单的 3.3V/5V TTL UART 接口、以 **57,600 波特率**与主机微控制器（Arduino、ESP32、树莓派）通信。

## 快速参考

| | |
|---|---|
| **工作电压（`VCC`）** | 3.6 V 至 6.0 V DC（标称 5.0 V） |
| **接口** | TTL UART（默认 57,600 bps）与 USB 1.1 |
| **指纹容量** | 300 个模板 |
| **光学分辨率** | 500 DPI |
| **窗口尺寸** | $14\text{ mm} \times 18\text{ mm}$ 有效光学玻璃棱镜 |
| **搜索/匹配时间** | $< 0.3\text{ seconds}$（在 300 个模板中做 1:N 搜索） |
| **安全等级指标** | 认假率（FAR）$< 0.001\%$，拒真率（FRR）$< 1.0\%$ |
| **工作电流** | 平均 $60\text{ mA}$ / 扫描峰值 $120\text{ mA}$ |

## 引脚分布

```pinout
module
```

模块引出一条 6 芯、1.27 mm 或 2.0 mm 间距的排线连接器：

| 引脚 | 线色 | 名称 | 类型 | 说明 |
|---|---|---|---|---|
| 1 | 红 | `VCC` | 电源 | 电源输入（+3.6 V 至 +6.0 V DC） |
| 2 | 黑 | `GND` | 电源 | 接地参考（0 V） |
| 3 | 黄 | `TX` | 数字输出 | UART 发送输出引脚（3.3V 逻辑电平） |
| 4 | 白 | `RX` | 数字输入 | UART 接收输入引脚（耐受 3.3V/5V） |
| 5 | 蓝 | `TOUCH` / `WAKE`| 数字输出 | 高电平有效的手指检测输出（手指接触棱镜时拉高） |
| 6 | 绿 | `3.3V` | 电源输出 | 3.3V 稳压输出引脚（最大 20 mA） |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 供电电压 | $V_{CC}$ | 3.6 | 5.0 | 6.0 | V | DC |
| 活动扫描电流 | $I_{active}$| — | 60 | 120 | mA | 蓝色 LED 点亮 |
| 待机电流 | $I_{sb}$ | — | 10 | — | mA | 空闲状态 |
| UART 波特率范围 | $Baud$ | 9600 | 57600 | 115200| bps | 可编程（`$N \times 9600$`） |
| 图像处理时间 | $t_{proc}$ | — | 0.2 | 0.5 | s | 特征向量提取 |
| 安全等级 | Level | 1 | 3 | 5 | — | 可配置 1（最低）至 5（最高） |

## 命令包结构

发送给 AS608 的所有命令都遵循 11 字节的帧格式：

- **帧头（2 字节）：** `0xEF 0x01`
- **地址（4 字节）：** `0xFF 0xFF 0xFF 0xFF`（默认广播设备地址）
- **包标识（1 字节）：** `0x01`（命令包）
- **包长度（2 字节）：** 负载长度 + 校验和
- **指令码（1 字节）：** 例如 `0x01`（取图像）、`0x02`（生成特征文件）、`0x03`（匹配指纹）、`0x06`（存储模板）
- **校验和（2 字节）：** 包标识 + 长度 + 指令 + 负载之和

## 接线

| AS608 引脚 | → | Arduino（SoftwareSerial） | ESP32 | 备注 |
|---|---|---|---|---|
| 红（`VCC`） | | 5V | 5V | 为 DSP 和蓝色 LED 供电 |
| 黑（`GND`）| | GND | GND | 系统地 |
| 黄（`TX`）| | Digital D2（软件串口 RX） | GPIO 16 (RX2) | 3.3V 逻辑输出 |
| 白（`RX`） | | Digital D3（软件串口 TX） | GPIO 17 (TX2) | 3.3V 逻辑输入 |
| 蓝（`TOUCH`）| | Digital D4 | GPIO 4 | 可选唤醒中断 |

## 示例（Arduino Adafruit_Fingerprint 库）

```cpp
#include <Adafruit_Fingerprint.h>

// 在引脚 2 (RX) 和 3 (TX) 上使用 SoftwareSerial
SoftwareSerial mySerial(2, 3);
Adafruit_Fingerprint finger = Adafruit_Fingerprint(&mySerial);

void setup() {
  Serial.begin(9600);
  while (!Serial);

  Serial.println("\nAS608 Fingerprint Sensor Test");
  finger.begin(57600);

  if (finger.verifyPassword()) {
    Serial.println("Found AS608 fingerprint sensor!");
  } else {
    Serial.println("Did not find fingerprint sensor :(");
    while (1);
  }

  finger.getTemplateCount();
  Serial.print("Sensor contains "); Serial.print(finger.templateCount); Serial.println(" enrolled templates");
}

void loop() {
  uint8_t p = finger.getImage();
  if (p == FINGERPRINT_OK) {
    Serial.println("Image taken");
    p = finger.image2Tz();
    if (p == FINGERPRINT_OK) {
      p = finger.fingerFastSearch();
      if (p == FINGERPRINT_OK) {
        Serial.print("MATCH FOUND! ID #"); Serial.print(finger.fingerID);
        Serial.print(" with confidence of "); Serial.println(finger.confidence);
      } else {
        Serial.println("No match found");
      }
    }
  }
  delay(50);
}
```

## 常见错误

- **使用错误的默认波特率：** 大多数 AS608 模块出厂配置为 **57,600 波特率**，而不是 9,600。在 8 位 Arduino 上必须把 SoftwareSerial 初始化为 57,600 波特率才能建立连接。
- **用功率不足的 3.3V 电源供 `VCC`：** 光学 LED 和 CMOS 传感器峰值电流可达 **120 mA**。从 3.3V 引脚给 `VCC` 供电会导致采集图像时电压跌落。

## 备注

- **AS608 与电容式指纹传感器（R503）对比：** 光学传感器（AS608）使用蓝光棱镜；电容式传感器（R503）使用扁平环形金属触点，外形更薄且防水性更好。
