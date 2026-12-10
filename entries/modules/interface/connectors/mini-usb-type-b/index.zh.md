## 概述

**USB 2.0 Mini-B 插座**是一种五触点设备连接器，用于较旧的相机、仪器和开发板。其触点名称为 VBUS、D−、D+、ID 和 GND。连接器外壳和固定脚与这五个接口触点分离，其 PCB 焊盘布局取决于确切的制造商零件。

## 快速参考

| 触点 | 信号 | 功能 |
|---:|---|---|
| 1 | VBUS | USB 总线电源，标称 5 V |
| 2 | D− | USB 2.0 数据负导体 |
| 3 | D+ | USB 2.0 数据正导体 |
| 4 | ID | Mini-USB 识别触点；普通 Mini-B 设备接线不使用它，除非指定功能需要 |
| 5 | GND | 电源和信号回流 |

## 设计与接线

将 D+ 和 D− 作为匹配对连接到 USB 收发器，并遵循控制器和应用所需的布局与保护。根据产品架构将 VBUS 作为总线电源输入或检测节点。充电或可用电流取决于协商的 USB 模式和电源，而不仅仅是连接器形状。

在布局 PCB 之前，请从所选**插座**图纸核实触点顺序；插头的配合面视图是镜像的。外壳到电路板地或机壳的连接是设计决策，连接器的安装脚不是额外的 USB 数据触点。Mini-B 和 Micro-B 在机械上不同，尽管它们共享这五个信号名称。

## 来源

- [USB-IF Type-C 规范，Mini-B 线缆组件表](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf)，Mini-B 触点-信号映射。
- [USB-IF 连接器合规更新](https://compliance.usb.org/index.asp?Format=Standard&UpdateFile=Cables+and+Connectors)，五触点要求和 ID 行为。
