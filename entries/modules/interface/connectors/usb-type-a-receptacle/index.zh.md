## 概述

**USB 2.0 Standard-A 插座**是一种四触点连接器，常用于计算机或集线器的下行端口。四个接口触点是 VBUS、D−、D+ 和 GND。金属外壳和安装脚与这些触点分离；它们的 PCB 焊盘和处理方式取决于所选连接器。

## 快速参考

| 触点 | 信号 | 功能 |
|---:|---|---|
| 1 | VBUS | 标称 5 V USB 总线电源 |
| 2 | D− | USB 2.0 数据负导体 |
| 3 | D+ | USB 2.0 数据正导体 |
| 4 | GND | 总线电源和信号回流 |

## 设计与接线

Standard-A 插座通常位于 USB 2.0 连接的**主机/下行**侧。将 D+ 和 D− 作为差分对连接到 USB 控制器，并遵循其布局和 ESD 指导。允许的负载或供电电流由 USB 电源模式和所连接设备决定，而不是由连接器形状决定。

使用所选插座制造商图纸确定焊盘编号、安装脚位置和外壳连接。插头配合面图纸和插座 PCB 封装视图是镜像关系；不要直接转置。本页描述四触点 USB 2.0 版本；USB 3.x 型号增加了触点，需要单独的引脚定义。

## 来源

- [USB-IF USB 2.0 规范](https://www.usb.org/document-library/usb-20-specification)，Standard-A 和 Standard-B 连接器分配。
- [USB-IF 电缆和连接器合规更新](https://compliance.usb.org/index.asp?Format=Standard&UpdateFile=Cables+and+Connectors)，标准 A 和 B 的四触点要求。
