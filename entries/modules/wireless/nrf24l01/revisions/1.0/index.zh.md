## 概述

原始 **nRF24L01** 在 QFN-20 封装中采用 Nordic 的 Enhanced ShockBurst 数据包引擎。此处的引脚图是裸 IC 的俯视图；常见的八引脚无线模块具有不同的连接器引脚排列。

### 与 nRF24L01+（v2.0）的主要区别

- **空中数据速率：** 仅支持 1 Mbps 和 2 Mbps。**不**支持 250 kbps 低速率长距离模式。
- **RF 灵敏度：** -85 dBm @ 1 Mbps / -82 dBm @ 2 Mbps（nRF24L01+ 在 250 kbps 时为 -94 dBm）。
- **SPI 速度：** 最大 8 MHz SPI 时钟（nRF24L01+ 升级为 10 MHz）。
- **信号检测：** 原始器件使用载波检测寄存器（`CD`），而 nRF24L01+ 使用接收功率检测器（`RPD`）寄存器。如 Nordic 产品规格所述，原始器件**确实支持**动态负载长度（`DYNPD`）和选择性确认。

QFN-20 有四个 VSS 接地焊盘、三个 VDD 电源焊盘、一个用于 RF 网络的独立 **VDD_PA** 输出，以及一个 **DVDD** 去耦输出。布局晶体和天线匹配网络时，请遵循 [Nordic nRF24L01 产品规格](https://devzone.nordicsemi.com/cfs-file/__key/support-attachments/beef5d1b77644c448dabff31668f3a47-aad1a46f307945a7b0204fd969e86bdf/content.pdf)。

已被当前的[修订版 2.0（nRF24L01+）](../../index.md)取代。
