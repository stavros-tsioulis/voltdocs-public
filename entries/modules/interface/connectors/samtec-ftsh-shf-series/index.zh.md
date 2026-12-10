## 概述

**FTSH** 和 **SHF** 是 Samtec 的 1.27 mm（0.050 英寸）双排排针系列。FTSH 是微型排针，提供多种引脚样式和可选护罩。SHF 是带罩 IDC 排针，用于兼容的 FFSD/FFTP 带状电缆组件。相似间距并不能使每个 FTSH 和 SHF 型号都直接配合；请检查确切的订购选项和电缆组件。

## 快速参考

| 系列 | 机械作用 | 选型要点 |
|---|---|---|
| FTSH | 细间距双排微型排针 | 柱长、引脚样式、护罩/键位选项、配合插座 |
| SHF | 带罩双排 IDC 排针 | 位置数、尾部样式、FFSD/FFTP 电缆选项 |

两个系列均使用 1.27 mm 间距。位置数、安装样式、镀层、电流额定值和 PCB 封装取决于所选零件。两个系列本身都不定义 JTAG、SWD、电源或其他信号功能。

## 选型与接线

先选择电缆或电路板配合件，然后根据完整的 FTSH 或 SHF 订货号核对其列出的可配合性。检查应力消除和护罩选项；Samtec 将 SHF 与可配合带应力消除 FFSD 组件的型号区分开来。在分配电路信号之前，请根据制造商图纸确认键位和 1 脚标记。

对于调试排针，请使用目标接口的引脚图和电压要求。常见的 Arm 10 引脚 Cortex Debug 连接器具有特定的 1.27 mm 布置，但不应对每个 1.27 mm 排针都套用该布置。

## 来源

- [Samtec FTSH 目录图纸](https://suddendocs.samtec.com/catalog_english/ftsh_th.pdf)，微型排针选项和配合件。
- [Samtec SHF/ESHF 目录图纸](https://suddendocs.samtec.com/catalog_english/shf.pdf)，带罩 IDC 选项和应力消除注意事项。
