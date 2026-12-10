## 概述

**USB 面板安装转接**将 USB 端口引到机壳壁，并通过线缆、小电路板或次级连接器引出信号。产品有 Type-A、Type-B 和 Type-C 配合面。有些是无源延长线；另一些包含 CC 电阻或有源功率协商电路。面板安装和次级连接器在不同产品之间没有通用的引脚编号。

## 快速参考

| 连接器面 | 转接板上需检查的信号 |
|---|---|
| USB 2.0 Type-A 或 Type-B | VBUS、D−、D+、GND；屏蔽处理 |
| USB Type-C | VBUS、GND、D+/D−、CC1/CC2，以及任何引出的 SuperSpeed/SBU 触点 |

带有 Type-C 外壳的线缆可能只引出 USB 2.0 信号。例如，Adafruit 的六线 Type-C 面板线缆引出电源、地、D−、D+、CC1 和 CC2，并包含 CC 下拉。其他转接产品具有不同的导线或电路。

## 选型与接线

从所需的 USB 数据速度、源/受电角色、电源模式和机壳开孔开始。然后选择原理图和机械图纸满足这些要求的组件。逐一追踪或用万用表测量每个次级触点到 USB 插座；不要根据线色或焊盘数量推断顺序。USB 数据对和屏蔽布线应适合所支持的速度。

对于 Type-C，在添加控制器电路之前，请检查组件上已安装的 CC 端接。对于更高功率或 USB Power Delivery，请使用明确额定该角色的组件和控制器。根据确切零件确认安装孔尺寸、面板厚度、应力消除和连接器方向。

## 来源

- [Adafruit Type-C 面板安装六线电缆](https://www.adafruit.com/product/6153)，示例导线和 CC 分配。
- [SparkFun USB-C 转接板](https://www.sparkfun.com/sparkfun-usb-c-breakout-horizontal-with-headers.html)，示例信号引出。
- [USB-IF USB Type-C 规范](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf)，插座接口触点。
