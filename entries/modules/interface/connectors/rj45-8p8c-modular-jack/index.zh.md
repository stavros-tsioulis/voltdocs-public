## 概述

**8P8C 模块化插座**有八个位置和八个配合触点。在以太网产品中常称为 RJ45 插座。插座给出编号的触点位置；它本身不分配以太网发送、接收或电源功能。PCB 焊盘位置、屏蔽、LED 以及任何集成磁性元件因零件而异。

## 快速参考

| 触点 | T568B 导线 | 电缆线对 |
|---:|---|---|
| 1 | 白/橙 | 2 |
| 2 | 橙 | 2 |
| 3 | 白/绿 | 3 |
| 4 | 蓝 | 1 |
| 5 | 白/蓝 | 1 |
| 6 | 绿 | 3 |
| 7 | 白/棕 | 4 |
| 8 | 棕 | 4 |

T568A 交换橙色和绿色线对的位置。正确端接的电缆将每个双绞线对保持在触点 **1–2、3–6、4–5 或 7–8** 上。直通跳线电缆两端应匹配所选方案。

## 设计与接线

对于典型的 10/100BASE-TX MDI 端口，触点 1–2 承载发送对，3–6 承载接收对；MDI-X 端口交换这些方向。千兆及更快以太网使用全部四个线对，Power over Ethernet 可能将电源放在电缆线对上。请围绕以太网 PHY、磁性元件、隔离和 PoE 电路进行设计，而不要假定插座引脚本身是 TX、RX 或电源引脚。

对于 PCB 布局，遵循所选插座的编号图纸，并检查它是否包含集成磁性元件、LED 或屏蔽脚。配合面触点顺序和 PCB 封装视图不同。用于非以太网应用的普通 8P8C 插座需要自己的接线定义。

## 来源

- [TE Connectivity，RJ45/8P8C 模块化插座概览](https://www.te.com/en/products/connectors/modular-jacks-plugs/rj45-connectors.html)，连接器位置和物理变体。
- [Fluke Networks，T568A 与 T568B](https://www.flukenetworks.com/knowledge-base/application-or-standards-articles-copper/differences-between-wiring-codes-t568a-vs)，电缆线对位置。
- [Microchip KSZ8061 PHY 数据手册](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/KSZ8061RNB-RND-10BASE-T-100BASE-TX-PHY-00002197F.pdf)，10/100 MDI 和 MDI-X 分配。
