## 概述

**FT232RL** 将 USB 2.0 全速连接桥接到带调制解调器控制和硬件流控线的 UART。它集成时钟发生器、USB 终端电阻、3.3 V 稳压器和 1,024 位 EEPROM（用于 USB 描述符和 CBUS 配置）。FT232RL 使用 28 引脚 SSOP；相关的 FT232RQ 使用不同的 32 引脚 QFN 引脚图。

## 快速参考

| 参数 | 数值 |
|---|---|
| 封装 | 28 引脚 SSOP（FT232RL） |
| 使用内部振荡器的 `VCC` | 4.0–5.25 V |
| `VCCIO` | 1.8–5.25 V；设定 UART 和 CBUS 逻辑电平 |
| `3V3OUT` | 3.3 V 稳压器输出，外部负载最高 50 mA |
| USB | USB 2.0 全速，12 Mb/s |
| UART | TTL 电平下 300 波特至 3 Mbaud |
| 缓冲 | 128 字节接收，256 字节发送 |
| 工作温度 | −40 至 +85 °C |

## 引脚图（SSOP-28，俯视图）

```text
           ┌────────────────┐
      TXD  │ 1           28 │ OSCO
     DTR#  │ 2           27 │ OSCI
     RTS#  │ 3           26 │ TEST
    VCCIO  │ 4           25 │ AGND
      RXD  │ 5           24 │ NC
      RI#  │ 6           23 │ CBUS0
      GND  │ 7           22 │ CBUS1
       NC  │ 8           21 │ GND
     DSR#  │ 9           20 │ VCC
     DCD#  │10           19 │ RESET#
     CTS#  │11           18 │ GND
    CBUS4  │12           17 │ 3V3OUT
    CBUS2  │13           16 │ USBDM
    CBUS3  │14           15 │ USBDP
           └────────────────┘
```

| 引脚 | 信号 | 功能 |
|---|---|---|
| 1、5 | `TXD`、`RXD` | UART 输出和输入；与目标 UART 交叉连接。 |
| 2、3 | `DTR#`、`RTS#` | 低电平有效调制解调器和流控输出。 |
| 6、9–11 | `RI#`、`DSR#`、`DCD#`、`CTS#` | 低电平有效调制解调器和流控输入。 |
| 4 | `VCCIO` | UART 和 CBUS I/O 电压电源。 |
| 7、18、21、25 | `GND`、`AGND` | 接地引脚。 |
| 8、24 | `NC` | 无连接。 |
| 12–14、22–23 | `CBUS4`、`CBUS2`、`CBUS3`、`CBUS1`、`CBUS0` | EEPROM 可配置控制/状态引脚。 |
| 15、16 | `USBDP`、`USBDM` | USB D+ 和 D−。 |
| 17 | `3V3OUT` | 内部稳压器输出；用 100 nF 去耦。 |
| 19 | `RESET#` | 低电平有效外部复位输入。 |
| 20 | `VCC` | 内核电源输入。 |
| 26 | `TEST` | 正常工作时连接到地。 |
| 27、28 | `OSCI`、`OSCO` | 可选外部 12 MHz 振荡器引脚。 |

## 接线说明

- 对于使用内部振荡器的典型 USB 总线供电设计，将 USB 5 V 施加到 `VCC`，并将 `VCCIO` 连接到 `VCC` 以获得 5 V UART 电平，或连接到 `3V3OUT` 以获得 3.3 V 电平。按 FTDI 应用电路旁路 `VCC` 和 `3V3OUT`。
- `VCCIO` 可单独供电以获得更低逻辑电平，但在总线供电设计中必须与 `VCC` 由同一电源供电。不要让它开路。
- 将 `TEST` 连接到地。使用内部振荡器时，让 `OSCI` 和 `OSCO` 保持开路。3.3 V 内核电源选项需要外部振荡器。
- `CBUS` 功能可在内部 EEPROM 中更改。默认包括发送/接收 LED 输出、RS-485 发送使能、电源使能和睡眠指示；依赖某个 CBUS 引脚前请检查实际编程配置。

来源：[FTDI FT232R 数据手册](https://ftdichip.cn/Support/Documents/DataSheets/ICs/DS_FT232R.pdf)。
