## 概述

**ESP-12E** 是围绕 Espressif ESP8266EX 构建的 Ai-Thinker Wi-Fi 模块。它在 22 焊盘表面贴装封装中包含 PCB 天线和 4 MB SPI Flash。其 CPU 可运行在 80 或 160 MHz，模块支持 2.4 GHz 802.11 b/g/n 网络。ESP-12E 是 3.3 V 器件；宿主板必须提供电源、启动拉电偏置以及所需 I/O 的访问。

## 快速参考

| 参数 | 数值 |
|---|---|
| 封装 | 22 焊盘 SMD 模块，约 16 × 24 × 3 mm |
| 电源 | 3.0–3.6 V；稳压器额定电流大于 300 mA |
| CPU 时钟 | 80 MHz，可配置为 160 MHz |
| Flash | 板载 4 MB SPI Flash |
| Wi-Fi | 2.4 GHz 802.11 b/g/n |
| ADC 输入 | 焊盘 2，0–1 V，10 位转换器 |
| 发射电流峰值 | Ai-Thinker 模块规格约 300 mA |
| 工作温度 | Ai-Thinker 产品规格 −20 至 +85 °C |

## 模块引脚图（俯视图，天线在上）

```text
                    ┌───── 天线 ─────┐
             RST   1│                 22│ TXD
             ADC   2│                 21│ RXD
              EN   3│                 20│ IO5
            IO16   4│                 19│ IO4
            IO14   5│                 18│ IO0
            IO12   6│                 17│ IO2
            IO13   7│                 16│ IO15
             VCC   8│                 15│ GND
                    └ 9 10 11 12 13 14 ┘
                      Flash 接口焊盘
```

| 焊盘 | 信号 | 用途 |
|---|---|---|
| 1、3 | `RST`、`EN` | 保持高电平以运行；拉低复位以重启。 |
| 2 | `ADC` | 0–1 V 模拟输入。 |
| 4–7 | `IO16`、`IO14`、`IO12`、`IO13` | GPIO；IO14/12/13 为 HSPI 时钟/MISO/MOSI。 |
| 8、15 | `VCC`、`GND` | 3.3 V 电源和地。 |
| 9–14 | `CS0`、`MISO`、`IO9`、`IO10`、`MOSI`、`SCLK` | 到板载 SPI Flash 的连接；保留这些焊盘。 |
| 16–18 | `IO15`、`IO2`、`IO0` | 启动拉电 GPIO。 |
| 19、20 | `IO4`、`IO5` | 通用 I/O；I²C 分配由软件定义。 |
| 21、22 | `RXD`、`TXD` | UART0 接收/发送，也是 GPIO3/GPIO1。 |

## 启动与接线

- 正常从 Flash 启动时，在 `EN` 和 `RST` 为高时保持 **IO15 低、IO0 高、IO2 高**。UART 下载模式则保持 IO0 低；其他启动拉电不变。
- VCC 连接到**焊盘 8**，不是焊盘 7。在模块附近放置本地 100 nF 和大容量电容，并按 Wi-Fi 发射峰值约 300 mA 确定稳压器尺寸。地为**焊盘 15**。
- 将 UART0 RXD（焊盘 21）和 TXD（焊盘 22）交叉连接到主机的 TX 和 RX。这些是 3.3 V 逻辑信号。不要将 5 V 直接施加到它们或 ADC 焊盘。
- 对于深度睡眠定时唤醒，通过适当的唤醒电路将 IO16 连接到 RST。按模块布局指南保持载板铜箔和高元件远离天线区域。
- 焊盘 9–14 暴露板载 Flash 接口。将其用作通用 I/O 可能阻止模块启动或访问其程序 Flash。

来源：[Ai-Thinker ESP-12E 数据手册](https://docs.ai-thinker.com/_media/esp8266/docs/esp12e_datasheet.pdf) 和 [Ai-Thinker ESP-12E 产品规格](https://ecksteinimg.de/Datasheet/AI-Thinker/esp-12e_product_specification_v1.0.pdf)。
