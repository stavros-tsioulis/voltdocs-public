## 概述

**VIPer22A**（VIPer22A-E / VIPer22ADIP-E）是 STMicroelectronics 制造的离线式单片开关电源（SMPS）初级开关 IC。它有 8 引脚通孔 **DIP-8** 和表面贴装 **SO-8** 两种封装，在单块硅片上单片集成了先进电流模式 PWM 控制器与坚固的 **$730\text{V}$ 击穿雪崩耐量功率 MOSFET**。

VIPer22A 在通用市电（$85\text{V} \dots 265\text{V}$ AC）下可提供高达 **$12\text{ Watts}$** 的隔离输出功率，在欧洲市电（$230\text{V}$ AC）下可提供高达 **$20\text{ Watts}$**，开关频率固定为 **$60\text{ kHz}$**，从而大幅减少离线电源系统的元件数量。它同时支持**隔离式反激变换器**（配光耦反馈）和**非隔离式离线降压变换器**（配直接电阻分压反馈），是**智能家电（洗衣机、微波炉、空调）、IoT 网关、LED 驱动器和紧凑型辅助电源模块**的首选。

## 快速参考

| | |
|---|---|
| **器件类型** | 单片离线式 SMPS 初级开关 IC |
| **封装** | 8 引脚 DIP（DIP-8 / SDIP-8） / SO-8 |
| **集成 MOSFET 耐压（$V_{DSS}$）**| **最小 $730\text{ V}$**（雪崩耐量） |
| **固定开关频率** | **$60\text{ kHz}$** |
| **输出功率能力** | **$12\text{ Watts}$**（宽市电 85–265V AC） / **$20\text{ Watts}$**（230V AC） |
| **工作供电范围（$V_{DD}$）**| **$8.0\text{ V}$ 至 $50.0\text{ V}$**（宽工作窗口） |
| **启动高压电流源**| 集成在 Drain 引脚上（启动时为 $V_{DD}$ 充电） |
| **保护功能** | 迟滞热关断（$170^\circ\text{C}$）、欠压锁定（UVLO）、过压保护 |

## 引脚分布（DIP-8 封装）

```
                            ┌───┴───┐
       (Source / GND) SOURCE 1│ 1   8│ DRAIN (Integrated 730V MOSFET)
       (Source / GND) SOURCE 2│ VIPer 7│ DRAIN (Integrated 730V MOSFET)
       (Opto Feedback)    FB 3│  22A  6│ DRAIN (Integrated 730V MOSFET)
       (Supply Voltage)  VDD 4│ DIP-8 5│ DRAIN (Integrated 730V MOSFET)
                            └───────┘
```

| 引脚 | 名称 | 类型 | 说明 |
|---|---|---|---|
| 1, 2 | `SOURCE` | 电源 / 地 | 初级源极连接（接初级电路地；内部检测 FET 回流端） |
| 3 | `FB` | 反馈输入 | 反馈控制引脚（接光耦集电极以进行 PWM 调节） |
| 4 | `VDD` | 电源输入 | 控制器供电引脚（接辅助绕组二极管和 $10\ \mu\text{F}$ 电容） |
| 5, 6, 7, 8 | `DRAIN` | 电源 / 高压 | 集成 730V MOSFET 漏极（接初级反激变压器绕组与启动母线） |

## 典型应用电路：隔离式 12V 1A 离线反激变换器

```
  Rectified 85V - 265V AC (+400V DC Bus)
                 │
                 ├───► [ Transformer Primary ] ───► [Pins 5-8: DRAIN]
                 │                                      VIPer22A
                 │                                  [Pins 1-2: SOURCE] ──► Primary GND
                 │
  Auxiliary Winding ──► [ 1N4148 Diode ] ──┬──────► [Pin 4: VDD]
                                           │            │
                                     [ 10µF Cap ]       └──► [Pin 3: FB] ──► [ PC817 Opto Collector ]
                                           │
                                      Primary GND
```

## 非隔离式离线降压拓扑

在对成本敏感的智能家居电器中，VIPer22A 可配置为非隔离式离线**降压变换器**，无需任何定制变压器即可将 $+325\text{V}$ 整流直流直接降到 $+5\text{V}$ 或 $+12\text{V}$：

```
  +325V DC In ───► [Pins 5-8: DRAIN]
                      VIPer22A
                   [Pins 1-2: SOURCE] ───► [ 1mH Power Inductor ] ───► +12V DC Out (Non-Isolated)
                                                 │
                                      [ Ultrafast Catch Diode ]
                                                 │
                                            Primary GND
```

## 常见错误

- **让引脚 5、6、7、8 彼此不相连：** 引脚 5、6、7、8 在内部全部连接到功率 MOSFET 的漏极，并充当器件的主要散热通道。在 PCB 上，应把四个引脚全部连到一片**宽阔的铜箔**上，以获得最佳散热效果。
- **VDD 引脚电压超过 50V：** $V_{DD}$ 引脚的绝对最大额定值为 $50\text{V}$。要确保辅助变压器绕组的匝比在轻载条件下不会产生过高电压。

## 备注

- **后缀说明：** `VIPer22ADIP-E` 是标准通孔 DIP-8；`VIPer22AS-E` 是 SO-8 表面贴装。
