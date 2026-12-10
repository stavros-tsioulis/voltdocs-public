## 概述

通常称为 **DB9** 的串行连接器在机械上是 **DE-9**，一种九触点 D-sub 外壳。本条目给出 PC 样式串口使用的传统 **RS-232 DTE** 信号分配。外壳和触点数量并不保证 RS-232：CAN、自定义 CNC 控制和其他系统可以复用 DE-9，但接线和电压不同。

## RS-232 DTE 快速参考

| 触点 | 信号 | DTE 端方向 | 含义 |
|---:|---|---|---|
| 1 | DCD | 输入 | 载波检测 |
| 2 | RXD | 输入 | 接收串行数据 |
| 3 | TXD | 输出 | 发送串行数据 |
| 4 | DTR | 输出 | 数据终端就绪 |
| 5 | GND | 回流 | 信号地 |
| 6 | DSR | 输入 | 数据装置就绪 |
| 7 | RTS | 输出 | 请求发送 |
| 8 | CTS | 输入 | 清除发送 |
| 9 | RI | 输入 | 振铃指示 |

## 接线与选型

对于基本的 PC 样式 DTE 连接，将 TXD 连接到另一设备的接收输入，将 RXD 连接到其发送输出，并提供公共信号回流。直通电缆适合 DTE 到 DCE 的配对；连接两个 DTE 端口通常需要零调制解调器交叉线。只有在所选设备和软件使用硬件流控制线时才需要它们。

RS-232 信号电平需要 RS-232 收发器。不要将微控制器的逻辑电平 UART 引脚直接连接到真正的 RS-232 端口。检查连接器是公头还是母头，查看其图纸上的触点编号，并记住配合面和焊接面视图是镜像的。金属外壳是独立的屏蔽或机壳连接，不是触点 5。

## 来源

- [FTDI UT232R RS-232 适配器数据手册](https://www.ftdichip.com/Support/Documents/DataSheets/Cables/DS_UT232R-500.pdf)，传统九触点 DTE 引脚分配和信号方向。
- [National Instruments 串行连接器映射](https://www.ni.com/en/support/documentation/supplemental/18/converting-an-rj50-serial-connector-to-db9-or-db25.html)，DE-9 串行分配和接口替代方案。
