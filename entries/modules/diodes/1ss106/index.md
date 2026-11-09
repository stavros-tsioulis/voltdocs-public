## Overview

The **1SS106** is a **silicon Schottky barrier diode** used for signal detection and small-current switching. The Jinan Jingheng version documented here has a **DO-35 glass axial package**. This corrects the earlier draft's SOD-323 description. It is suited to detector and RF work where low capacitance matters, but its reverse and current ratings are modest.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Maximum reverse voltage | 10 V | Absolute rating, 25 °C |
| Maximum average rectified current | 30 mA | Absolute rating, 25 °C |
| Forward current | 4.5 mA min | At $V_F = 1$ V, 25 °C |
| Maximum reverse current | 70 µA | At $V_R = 6$ V, 25 °C |
| Maximum junction capacitance | 1.5 pF | At $V_R = 1$ V, 1 MHz, 25 °C |
| Minimum rectification efficiency | 70% | Manufacturer's 40 MHz detector test circuit |

## Polarity and use

```pinout
ic
```

The **color band marks the cathode**; the opposite lead is the anode. For an envelope detector, connect the anode to the incoming RF signal and the cathode to the rectified node, then select a load and filter capacitor for the modulation bandwidth.

```text
RF input ── A |>| K ── detected node ── load/filter to ground
```

The **4.5 mA at 1 V** entry is a *minimum current under a test bias*, not a 1 V fixed forward drop. The **70 µA** reverse-current limit can be important in high-impedance circuits. Check a candidate's actual manufacturer datasheet before substituting it for a differently packaged 1SS106 or for a 1N4148: the latter's voltage and current limits are not represented by this part.

## Common mistakes

- **Using a SOD-323 footprint.** This documented version is an axial DO-35 device.
- **Treating it as a general 1N4148 replacement.** Its reverse limit is only 10 V and average rectified current is 30 mA.
- **Reversing the band.** The band identifies the cathode, which sets detector polarity.

## Source

- [Jinan Jingheng 1SS106 datasheet](https://www.jingheng.cn/uploadfiles/files/20200630112949_3457.pdf); values and package description refer to this manufacturer.
