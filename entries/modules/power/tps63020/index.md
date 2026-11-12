## Overview

The **TPS63020** is a Texas Instruments single-inductor synchronous buck-boost converter for 1.8–5.5 V inputs and adjustable 1.2–5.5 V outputs. It switches at a nominal 2.4 MHz and comes in a 3 × 4 mm VSON-14 package. The related TPS63021 has a fixed 3.3 V output.

TI describes **up to 3 A output capability**, but current depends on input voltage, output setting, thermal design, and external parts. Its headline operating point is **2 A at 3.3 V output with input above 2.5 V**. The 4 A figure is a typical *switch-current limit*, not a guaranteed output current. See the [TI TPS6302x datasheet](https://www.ti.com/lit/ds/symlink/tps63020.pdf) for operating curves and design examples.

## Pinout (VSON-14, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `VINA` | Control-stage supply; bypass near ground. |
| 2 | `GND` | Control and logic ground. |
| 3 | `FB` | Adjustable-output feedback; connect to `VOUT` for fixed-output TPS63021. |
| 4, 5 | `VOUT` | Regulated output; join both pins. |
| 6, 7 | `L2` | One end of the inductor; join both pins. |
| 8, 9 | `L1` | Other end of the inductor; join both pins. |
| 10, 11 | `VIN` | Power-stage supply; join both pins. |
| 12 | `EN` | High enables, low disables; do not leave open. |
| 13 | `PS/SYNC` | Low enables Power Save, high disables it, or apply a sync clock; do not leave open. |
| 14 | `PG` | Open-drain power-good output; may be left open. |
| Exposed pad | `PGND` | Power ground; solder to PCB ground copper. |

## Basic connection

Connect one inductor between the joined `L1` pins and joined `L2` pins. Put input capacitors close to the two `VIN` pins and the power-ground pad, and output capacitors close to the two `VOUT` pins and the pad. Decouple `VINA` to `GND`; TI's example uses 100 nF. For TPS63020, connect an output-to-ground divider to `FB`. The nominal feedback voltage is 0.5 V, so `VOUT ≈ 0.5 V × (1 + Rtop/Rbottom)`.

Use `EN` and `PS/SYNC` at defined logic levels. If using `PG`, add a pull-up appropriate for the receiving logic. TI recommends an inductor of at least 1 µH, with 1 or 1.5 µH for 1.5–2 A loads, and provides a table of output-capacitor combinations to suit the internal compensation.
