## 概述

**USB 2.0 Micro-B 插座**是一种五触点连接器，通常用于 USB 设备或充电输入。五个标准化触点功能是 VBUS、D−、D+、ID 和 GND。金属外壳和安装脚是额外的机械或屏蔽连接，其 PCB 焊盘编号因连接器制造商而异。本条目描述接口触点，而不是某一家供应商的焊盘图形。

## 快速参考

| 触点 | 信号 | 功能 |
|---:|---|---|
| 1 | VBUS | USB 总线电源，标称 5 V |
| 2 | D− | USB 2.0 数据负导体 |
| 3 | D+ | USB 2.0 数据正导体 |
| 4 | ID | On-The-Go 识别；普通 Micro-B 设备使用时保持开路，除非设计另有规定 |
| 5 | GND | 电源和信号回流 |

## 设计与接线

按照电路板和收发器指导，将 D+ 和 D− 作为匹配的 USB 差分对布线。在设计需要的位置放置 ESD 保护，并保持连接器到保护器件路径短。提供合适的 VBUS 输入路径，并遵循设备控制器关于 VBUS 检测和取电的规则；仅有一个 Micro-B 连接器并不授权特定充电电流。

**引脚 4 是真实触点。** 只引出 VBUS、D−、D+ 和 GND 的四焊盘转接板是从转接板省略了 ID 信号，而不是从连接器省略。在分配 PCB 焊盘编号或外壳脚之前，请检查确切插座的图纸；插头和插座视图互为镜像。不要假定外壳在内部连接到引脚 5。

## 来源

- [USB-IF 电池充电 1.2 合规文档](https://www.usb.org/sites/default/files/USB_Battery_Charging_1.2.pdf)，Micro-B 触点编号和信号。
- [USB-IF 连接器合规更新](https://compliance.usb.org/index.asp?Format=Standard&UpdateFile=Cables+and+Connectors)，五触点要求和 ID 行为。
