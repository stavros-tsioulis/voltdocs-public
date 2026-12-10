## 概述

**IMX219**（具体型号为 IMX219PQ）是 Sony 生产的 $1/4\text{"}$ 808 万像素背照式堆叠 CMOS 图像传感器。它采用 Exmor R 技术、$1.12\ \mu\text{m} \times 1.12\ \mu\text{m}$ 方形像素阵列、内部 10 位 A/D 转换器和 2 通道 MIPI CSI-2 高速串行输出接口，是官方 **Raspberry Pi Camera Module v2** 的核心器件。

IMX219 可拍摄全分辨率 $3280 \times 2464$ 像素静态照片，并输出 1080p30、720p60 或 640x480p90 视频，被广泛用于 Raspberry Pi 和 NVIDIA Jetson 计算机视觉流水线（OpenCV、OpenCV-CUDA、picamera2、libcamera）、AI 目标检测和机器人视觉。

## 快速参考

| | |
|---|---|
| **光学格式** | 1/4 英寸（$3.674\text{ mm} \times 2.760\text{ mm}$ 有效区域） |
| **有效像素阵列** | $3280 \text{ (H)} \times 2464 \text{ (V)}$（约 808 万像素） |
| **像素尺寸** | $1.12\ \mu\text{m} \times 1.12\ \mu\text{m}$ |
| **彩色滤光阵列** | Bayer RGB 图案 |
| **输出接口** | 2 通道 MIPI CSI-2（每通道最高 755 Mbps） |
| **控制接口** | $I^2C$ CCI 控制总线（`0x10`） |
| **视频模式** | 1080p30、720p60、640x480p90 |
| **连接器** | 15 针 1.0 mm 间距 FPC 排线（标准 Pi CSI 连接器） |

## 连接器引脚分布（Raspberry Pi 15 针 CSI 排线）

```pinout
module
```

```
        Pin 1 (GND) ────────────────────── Pin 15 (GND)
        [ 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 ]
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1 | `GND` | 电源 | 接地参考（0 V） |
| 2 | `CAM_D0_N` | MIPI 输出 | MIPI CSI 数据通道 0（-） |
| 3 | `CAM_D0_P` | MIPI 输出 | MIPI CSI 数据通道 0（+） |
| 4 | `GND` | 电源 | 地 |
| 5 | `CAM_D1_N` | MIPI 输出 | MIPI CSI 数据通道 1（-） |
| 6 | `CAM_D1_P` | MIPI 输出 | MIPI CSI 数据通道 1（+） |
| 7 | `GND` | 电源 | 地 |
| 8 | `CAM_CLK_N` | MIPI 输出 | MIPI CSI 时钟通道（-） |
| 9 | `CAM_CLK_P` | MIPI 输出 | MIPI CSI 时钟通道（+） |
| 10 | `GND` | 电源 | 地 |
| 11 | `CAM_GPIO` / `SHUTDOWN` | 数字输入 | 摄像头使能 / LED 控制 |
| 21 | `SCL` | 数字输入 | $I^2C$ 时钟 |
| 13 | `SDA` | 数字输入 / 输出 | $I^2C$ 数据 |
| 14 | `3V3` | 电源 | +3.3 V 电源 |
| 15 | `GND` | 电源 | 地 |

## 规格参数

| 参数 | 符号 | 最小值 | 典型值 | 最大值 | 单位 | 条件 |
|---|---|---|---|---|---|---|
| 模拟供电电压 | $V_{ANA}$ | 2.6 | 2.8 | 3.0 | V | 传感器模拟核心 |
| 数字供电电压| $V_{DIG}$ | 1.1 | 1.2 | 1.3 | V | 传感器数字核心 |
| I/O 供电电压 | $V_{IO}$ | 1.7 | 1.8 | 1.9 | V | 接口逻辑 |
| 最大帧率（8MP） | $FPS_{8M}$ | — | 30 | 30 | fps | $3280 \times 2464$ 全分辨率 |
| 最大帧率（1080p）| $FPS_{1080p}$| — | 47 | 60 | fps | $1920 \times 1080$ 裁剪 |
| 最大帧率（720p） | $FPS_{720p}$ | — | 90 | 90 | fps | $1280 \times 720$ 合并 |
| 灵敏度 | $S_{sens}$ | — | 214 | — | mV/lux-sec | 绿色通道 |
| 动态范围 | $DR$ | — | 67 | — | dB | 最大动态范围 |

## 支持的视频模式

| 模式 | 分辨率 | 宽高比 | 最大帧率 | 视场 | 合并 / 裁剪 |
|---|---|---|---|---|---|
| 0 | $3280 \times 2464$ | 4:3 | 30 fps | 全幅 | 无（全传感器阵列） |
| 1 | $1920 \times 1080$ | 16:9 | 30 / 60 fps | 部分 | 部分裁剪（$1080\text{p}$） |
| 2 | $1280 \times 720$ | 16:9 | 60 / 90 fps | 部分 | $2 \times 2$ 合并 |
| 3 | $640 \times 480$ | 4:3 | 90 fps | 部分 | $4 \times 4$ 合并 |

## 接线

IMX219 摄像头模块通过柔性扁平排线（FFC）直接连接到 Raspberry Pi 单板计算机上的 15 针 MIPI CSI-2 连接器：

- 在标准 Pi 4 主板上，排线方向应使 **蓝色塑料补强片背向以太网 / USB 端口**（触点朝向 HDMI 端口）。
- 用力按下卡扣锁紧排线。

## 示例（Raspberry Pi OS 上的 Python `libcamera` / `picamera2`）

```python
from picamera2 import Picamera2
import time

picam2 = Picamera2()

# Configure for 1920x1080 30fps stream
camera_config = picam2.create_preview_configuration(main={"size": (1920, 1080)})
picam2.configure(camera_config)

picam2.start()
print("Streaming video... capturing image in 2 seconds.")
time.sleep(2)

picam2.capture_file("test_image.jpg")
print("Image saved to test_image.jpg")

picam2.stop()
```

## 常见错误

- **将 FFC 排线反向插入：** 排线触点朝向错误会导致摄像头检测失败（`No camera detected`）。
- **尝试通过 GPIO SPI 引脚连接：** IMX219 输出原始 MIPI CSI-2 差分信号（最高 755 Mbps）。它 **无法连接到标准 SPI GPIO 引脚** 或 8 位微控制器（Arduino）。

## 注意事项

- **IMX219 与 OV5647 及 IMX477 对比：** OV5647 是最初的 500 万像素 Camera v1；IMX219 是 800 万像素 Camera v2；IMX477 是 1230 万像素高质量相机，支持可互换的 C/CS 卡口镜头。
