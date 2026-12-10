## 概述

**OV2640** 是由 OmniVision Technologies 制造的 $1/4\text{"}$ 200 万像素 UXGA（$1600 \times 1200$）CMOS 图像传感器。OV2640 与标准并行相机传感器的主要区别在于其**集成的硬件 JPEG 压缩编码引擎**。

OV2640 在传输之前直接在传感器内部将原始图像帧压缩为轻量的 JPEG 字节流，使 RAM 和处理能力有限的微控制器——尤其是 **ESP32-CAM（AI-Thinker）** 开发板——无需数兆字节的外部帧缓冲区，即可通过 Wi-Fi 传输实时视频并拍摄高分辨率照片。

## 快速参考

| | |
|---|---|
| **光学格式** | 1/4 英寸（$3.52\text{ mm} \times 2.64\text{ mm}$） |
| **有效像素阵列** | $1600 \text{ (H)} \times 1200 \text{ (V)}$（约 200 万像素 UXGA） |
| **像素尺寸** | $2.2\ \mu\text{m} \times 2.2\ \mu\text{m}$ |
| **硬件 JPEG 编码器** | 内置（输出压缩 JPEG、YUV422、RGB565 或 RAW） |
| **控制接口** | SCCB（兼容 $I^2C$，默认地址 `0x30`） |
| **数据接口** | 8 位并行 DVP（`Y0`–`Y7`、`PCLK`、`VSYNC`、`HREF`、`XCLK`） |
| **帧率** | 15 fps（UXGA $1600\times 1200$）、30 fps（SVGA $800\times 600$）、60 fps（CIF） |
| **连接器** | 24 引脚 0.5 mm 间距 FPC 柔性连接器 |

## 引脚图（24 引脚 FPC 柔性连接器）

```pinout
module
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `VCC` / `DOVDD` | 电源 | 数字 I/O 电源（+2.8 V DC） |
| 2 | `GND` | 电源 | 地（0 V） |
| 3 | `Y2` / `D0` | 输出 | 并行数据位 2（DVP D0） |
| 4 | `Y3` / `D1` | 输出 | 并行数据位 3（DVP D1） |
| 5 | `Y4` / `D2` | 输出 | 并行数据位 4（DVP D2） |
| 6 | `Y5` / `D3` | 输出 | 并行数据位 5（DVP D3） |
| 7 | `Y6` / `D4` | 输出 | 并行数据位 6（DVP D4） |
| 8 | `Y7` / `D5` | 输出 | 并行数据位 7（DVP D5） |
| 9 | `Y8` / `D6` | 输出 | 并行数据位 8（DVP D6） |
| 10 | `Y9` / `D7` | 输出 | 并行数据位 9（DVP D7） |
| 11 | `PCLK` | 输出 | 像素时钟输出 |
| 12 | `XCLK` | 输入 | 主时钟输入（通常由 MCU 产生 20 MHz） |
| 13 | `HREF` | 输出 | 水平参考 / 行同步输出 |
| 14 | `VSYNC` | 输出 | 垂直同步 / 帧起始输出 |
| 15 | `RESET` | 输入 | 低电平有效硬件复位引脚 |
| 16 | `PWDN` | 输入 | 高电平有效掉电引脚 |
| 17 | `SIOC` / `SCL` | 输入 | SCCB 时钟（$I^2C$ SCL） |
| 18 | `SIOD` / `SDA` | I/O | SCCB 数据（$I^2C$ SDA） |
| 19–24| `AGND`、`AVDD`、`DVDD`| 电源 | 模拟与核心电源引脚 |

## 规格

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 模拟电源电压 | $AVDD$ | 2.5 | 2.8 | 3.0 | V | 传感器核心模拟 |
| 数字核心电压 | $DVDD$ | 1.14 | 1.2 | 1.3 | V | 内部逻辑 |
| I/O 电压 | $DOVDD$| 1.71 | 2.8 | 3.3 | V | DVP 总线逻辑 |
| 活动电源电流 | $I_{active}$| — | 125 | 140 | mA | 15 fps UXGA JPEG |
| 待机电流 | $I_{standby}$| — | 600 | — | µA | 软件待机 |
| 主时钟频率 | $f_{XCLK}$ | 6 | 20 | 27 | MHz | 由 MCU 输入 |
| 灵敏度 | $S_{sens}$ | — | 0.6 | — | V/Lux-sec| 绿色通道 |

## 推荐分辨率

| 帧尺寸 | 分辨率 | 图像格式 | 典型 JPEG 大小 |
|---|---|---|---|
| UXGA | $1600 \times 1200$ | JPEG | ~100–150 KB |
| SXGA | $1280 \times 1024$ | JPEG | ~80–120 KB |
| XGA | $1024 \times 768$ | JPEG | ~50–80 KB |
| SVGA | $800 \times 600$ | JPEG | ~30–50 KB |
| VGA | $640 \times 480$ | JPEG | ~15–30 KB |
| QVGA | $320 \times 240$ | JPEG | ~6–12 KB |

## 接线（ESP32-CAM AI-Thinker 开发板引脚）

在 ESP32-CAM 开发板上，24 引脚连接器已预先连接到 ESP32 的 GPIO：

| OV2640 信号 | ESP32 GPIO | 功能 |
|---|---|---|
| `Y2`–`Y9` (D0–D7) | GPIO 5, 18, 19, 21, 36, 39, 34, 35 | 8 位并行 DVP 数据总线 |
| `PCLK` | GPIO 22 | 像素时钟 |
| `XCLK` | GPIO 0 | 主时钟（20 MHz PWM） |
| `HREF` | GPIO 23 | 行同步 |
| `VSYNC` | GPIO 25 | 帧同步 |
| `SIOC` (SCL) | GPIO 27 | SCCB 控制时钟 |
| `SIOD` (SDA) | GPIO 26 | SCCB 控制数据 |
| `PWDN` | GPIO 32 | 掉电 |
| `RESET` | -1 (tied High) | 复位 |

> [!WARNING]
> UXGA 分辨率的 PSRAM 要求：
> - 高分辨率（$1600 \times 1200$ UXGA 或 $1280 \times 1024$ SXGA）的帧缓冲区需要在**外部 PSRAM**（伪静态 RAM）中分配大容量内存缓冲区。
> - 没有外部 PSRAM 的板子（例如没有 IPEX/PSRAM 的基础 ESP32 芯片）由于内部 SRAM 有限（$520\text{ KB}$），分辨率被限制在 $\le 640 \times 480$（VGA）。

## 示例（Arduino ESP32 `esp_camera` Web 服务器）

```cpp
#include "esp_camera.h"
#include <WiFi.h>

// 选择 AI THINKER 相机型号
#define CAMERA_MODEL_AI_THINKER
#include "camera_pins.h"

void setup() {
  Serial.begin(115200);

  camera_config_t config;
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;
  config.pin_d0 = Y2_GPIO_NUM;
  config.pin_d1 = Y3_GPIO_NUM;
  config.pin_d2 = Y4_GPIO_NUM;
  config.pin_d3 = Y5_GPIO_NUM;
  config.pin_d4 = Y6_GPIO_NUM;
  config.pin_d5 = Y7_GPIO_NUM;
  config.pin_d6 = Y8_GPIO_NUM;
  config.pin_d7 = Y9_GPIO_NUM;
  config.pin_xclk = XCLK_GPIO_NUM;
  config.pin_pclk = PCLK_GPIO_NUM;
  config.pin_vsync = VSYNC_GPIO_NUM;
  config.pin_href = HREF_GPIO_NUM;
  config.pin_sscb_sda = SIOD_GPIO_NUM;
  config.pin_sscb_scl = SIOC_GPIO_NUM;
  config.pin_pwdn = PWDN_GPIO_NUM;
  config.pin_reset = RESET_GPIO_NUM;
  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;

  if(psramFound()){
    config.frame_size = FRAMESIZE_UXGA; // 1600x1200
    config.jpeg_quality = 10;           // 0-63（数值越低画质越高）
    config.fb_count = 2;
  } else {
    config.frame_size = FRAMESIZE_SVGA; // 800x600
    config.jpeg_quality = 12;
    config.fb_count = 1;
  }

  // 相机初始化
  esp_err_t err = esp_camera_init(&config);
  if (err != ESP_OK) {
    Serial.printf("Camera init failed with error 0x%x", err);
    return;
  }
  Serial.println("OV2640 camera initialized successfully!");
}

void loop() {
  // 捕获相机帧
  camera_fb_t * fb = esp_camera_fb_get();
  if(!fb) {
    Serial.println("Camera capture failed");
    return;
  }
  
  Serial.printf("Captured JPEG: %u bytes\n", fb->len);
  
  // 将帧缓冲区归还内存池
  esp_camera_fb_return(fb);
  delay(5000);
}
```

## 常见错误

- **未锁紧 24 引脚 FPC 连接器：** 插入柔性排线后，必须将 ESP32-CAM 24 引脚插座上的小型黑色翻盖锁扣压平锁紧。未锁紧的排线会导致像素时钟缺失或图像损坏。
- **推流时 ESP32-CAM 过热：** 连续 15 fps 视频推流会使 ESP32 芯片和 3.3V LDO 稳压器迅速升温（约 $60^\circ\text{C}$）。请确保通风良好或加装散热片。

## 备注

- **OV2640 与 OV5640 对比：** OV2640 是 200 万像素 UXGA，采用并行 DVP；OV5640 是 500 万像素 QSXGA，具备自动对焦和 MIPI CSI/DVP 接口。
