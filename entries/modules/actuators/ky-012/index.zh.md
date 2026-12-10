# KY-012 有源压电蜂鸣器模块

## 概述

Joy-IT SensorKit KY-012 包含一个**有源**压电蜂鸣器。在其信号（`S`）和地（`−`）位置之间施加直流电压会产生约 2.5 kHz 的固定音调；控制器无需生成该载波频率。此描述针对 Joy-IT 板。其他以 KY-012 销售的模块可能以不同方式连接中间位置，因此请检查实际板上的标记和文档。

## 快速参考

| 参数 | Joy-IT SensorKit KY-012 |
|---|---|
| 工作驱动 | S 与 GND 之间 3.3–5 V |
| 最大电流 | 30 mA |
| 音调频率 | 2.5 kHz ± 300 Hz |
| 最小声音输出 | 85 dB；指南未说明测量距离 |
| 工作温度 | −20 至 +70 °C |
| 列出的模块尺寸 | 19 × 15.5 × 11 mm |

## 排针与接线

Joy-IT 手册显示三个位置，标记为 `S`、`+` 和 `−`。其 Arduino 和 Raspberry Pi 示例仅连接 **S 和 −**，中间 `+` 位置保持开路。手册描述有源蜂鸣器在 S 与地之间施加 3–5 V 时发声。不要假定该板上必须为中间位置供电。如果使用其他 KY-012 克隆件，请先核实内部连接再上电。

```text
controller digital output ── S
controller ground ──────── −
middle + position ──────── open in the Joy-IT examples
```

将 S 置高使蜂鸣器发声，置低使其静音。30 mA 最大电流可能超过微控制器的安全输出电流；请检查具体引脚额定值，或使用晶体管驱动器。如果通过驱动器使用外部电源，请与控制器共享所需接地参考。PWM 模式可以开关声音，但不能像无源 KY-006 那样调谐内部振荡器。

## 来源

- [Joy-IT SensorKit KY-012 指南和规格](https://www.sensorkit.joy-it.net/en/sensors/ky-012)
- [Joy-IT KY-012 手册，S 到地接线示例](https://joy-it.net/files/files/Produkte/COM-KY012APB/COM-KY012APB_Manual_2024-05-06.pdf)
