## Overview

The **TPS63000** is a Texas Instruments adjustable-output synchronous buck-boost converter for 1.8–5.5 V inputs. A single inductor lets it regulate while input voltage moves above or below the output setting. The adjustable output range is 1.2–5.5 V, and the switching frequency is nominally 1.5 MHz. The related TPS63001 and TPS63002 are fixed-output versions.

Output current depends on input and output conditions. TI specifies **up to 1.2 A at 3.3 V** in step-down operation with 3.6–5.5 V input, and **up to 800 mA at 3.3 V** in boost operation when input exceeds 2.4 V. See the [TI TPS6300x datasheet](https://www.ti.com/lit/ds/symlink/tps63000.pdf) for current and efficiency curves.

## Pinout (VSON-10, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `VOUT` | Regulated output; connect output capacitor. |
| 2 | `L2` | Second inductor switch node. |
| 3 | `PGND` | Power-stage ground and capacitor return. |
| 4 | `L1` | First inductor switch node. |
| 5 | `VIN` | Supply for the power stage. |
| 6 | `EN` | High enables; low disables. |
| 7 | `PS/SYNC` | Low enables Power Save, high disables it, or apply a synchronization clock. |
| 8 | `VINA` | Supply for the control stage. |
| 9 | `GND` | Control and logic ground. |
| 10 | `FB` | Adjustable-output feedback input; tie to `VOUT` on fixed-output versions. |
| Exposed pad | `PGND` | Thermal pad electrically connected to power ground. |

## Basic connection

Connect the inductor directly between `L1` and `L2`. Place input and output capacitors close to `VIN`, `VOUT`, and `PGND`; connect `VINA` to the input through the filter shown in TI's typical application circuit. The datasheet example uses a 2.2 µH inductor, a 100 Ω filter resistor, and a 0.1 µF control-supply capacitor.

For the adjustable TPS63000, connect a resistor divider from `VOUT` to ground with its midpoint at `FB`. Its nominal feedback reference is 0.5 V, giving `VOUT ≈ 0.5 V × (1 + Rtop/Rbottom)`. Check inductor saturation current, capacitor ratings, and PCB layout against the chosen input and load range. Keep both switch-node copper areas compact and route feedback away from them.
