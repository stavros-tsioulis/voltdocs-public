## Overview

The **DS3218** is a DSServo digital, high-torque RC position servo. The manufacturer's datasheet covers both **180° and 270° travel variants** under this model name; identify the actual variant before mapping pulse width to angle. It is suitable for loaded linkages and robot joints when the supply and mechanical mounting can handle its peak current and torque.

## Quick reference

| Parameter | At 5 V | At 6.8 V |
|---|---:|---:|
| No-load speed per 60° | 0.16 s | 0.14 s |
| Stall torque | 18 kg·cm | 21.5 kg·cm |
| Stall current | 1.8 A | 2.2 A |
| Idle current | 4 mA | 5 mA |

The operating supply range is **4.8–6.8 V**. The datasheet gives a 40 × 20 × 40.5 mm body, 60 g weight, dual bearings, 300 ± 5 mm cable, and IP66 rating. The operating temperature range is −15 to +70 °C. Waterproof performance applies to the manufacturer's specified product, but connector and assembly protection still depend on the installation.

## Connections

```pinout
ic
```

The diagram identifies **electrical functions**, not verified cavity positions or wire colors. Confirm the cable's actual ground, power and signal wires against the supplied servo before connecting a battery.

| Connection | Purpose |
|---|---|
| `GND` | Supply return and control-signal reference |
| `V+` | Regulated 4.8–6.8 V supply |
| `SIGNAL` | Servo position pulses, 3.3–5 V high level shown in the datasheet |

## Control

The manufacturer specifies **500–2500 µs** command pulses, **1500 µs** neutral, a **3 µs** dead band and **50–330 Hz** operating frequency. The same pulse range spans either 180° or 270° depending on the supplied variant. Start near neutral and expand the command range gradually to avoid forcing a mechanical stop.

```text
Regulated 4.8–6.8 V supply + ─── V+
Supply ground                 ─── GND ─── controller ground
Controller servo-pulse pin    ─── SIGNAL
```

> [!WARNING]
> Budget at least the specified **2.2 A stall current at 6.8 V per servo** for wiring and the power source. Servo power must not pass through a controller GPIO. A stalled linkage can hold this current and heat the motor, so set travel limits and prevent jams.

The torque values are **stall** ratings, not continuous output ratings. The datasheet does not state a continuous duty torque or a gear material; do not infer those from other DS3218-labelled products.

## Source

- [DSServo DS3218 datasheet](https://www.dsservo.com/d_file/DS3218%20datasheet.pdf)
