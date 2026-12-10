# PS1240P02BT 压电蜂鸣器

## 概述

TDK PS1240P02BT 是一款两端通孔压电发声器。它**没有内部振荡器**：外部电路必须施加交替波形才能产生音调。TDK 用 4 kHz 矩形波规定其声音输出。检查尺寸和声学额定值时请使用确切零件号；更薄的 PS1240P02CT3 是规格不同的独立零件。

## 快速参考

| 参数 | PS1240P02BT |
|---|---|
| 技术 | 外驱式压电蜂鸣器，TDK PS 系列 |
| 额定测试驱动 | 4 kHz 时 3 V<sub>0–p</sub> 矩形波 |
| 声压 | 额定测试条件下 10 cm 处至少 70 dB(A) |
| 最大输入 | 30 V<sub>0–p</sub>，**无直流偏置** |
| 工作温度 | −10 至 +70 °C |
| 本体尺寸 | Ø12.2 ± 0.5 mm × 6.5 ± 0.5 mm |
| 端子间距 | 5 mm |

70 dB(A) 数值是在 25 ± 5 °C、60 ± 10% 相对湿度下，以 4 kHz、3 V<sub>0–p</sub> 矩形驱动测得的最低值。它不是每个频率或电压下的保证输出。

## 端子与驱动

两根引线跨接在压电元件上。TDK 的目录图纸没有为任一引线分配正负功能；本条目中的端子标签标识两个连接，不是电气极性。在它们**之间**施加驱动波形。稳定直流电源不会产生连续音调。

```text
oscillator / driver output ── PIEZO_A  [ PS1240P02BT ]  PIEZO_B ── driver return
```

对于简单的低压演示，定时器或微控制器输出可以产生约 4 kHz 方波，另一根引线接电路地，前提是遵守输出的电压和电流限制。更响亮的声音可能需要专用驱动器或推挽电路。保持蜂鸣器两端电压在 TDK 的 30 V<sub>0–p</sub> 最大值内，且无直流偏置；请单独检查驱动器自身的限制。

## 机械与应用说明

圆柱形本体用于通孔安装，两个引脚间距 5 mm。TDK 列出了该零件的波峰焊。声级取决于驱动频率、波形、电压和安装，因此如果需要特定警报声，请对电路进行声学调谐。目录提供了正弦和矩形驱动的频率-声压曲线。

不要替换为 PS1240P02CT3 规格：该变体本体高度为 3.5 mm，规定的最低声压不同。不要假定通用“PS1240”列表标识此确切 BT 版本。

## 来源

- [TDK PS1240P02BT 产品页面](https://product.tdk.com/en/search/sw_piezo/sw_piezo/piezo-buzzer/info?part_no=PS1240P02BT)
- [TDK PS 系列压电蜂鸣器目录，PS1240P02BT 页](https://product.tdk.com/en/system/files/dam/doc/product/sw_piezo/sw_piezo/piezo-buzzer/catalog/piezoelectronic_buzzer_ps_en.pdf)
