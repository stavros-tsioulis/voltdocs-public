## Overview

The **RT8125E** is a Richtek synchronous buck controller for external high-side and low-side N-channel MOSFETs. Its controller supply (`VCC`) operates from 4.5–13.2 V; the separate power-stage input can be 1.5–24 V. The specified output operating range is 0.3–3.3 V, with a nominal 300 kHz switching frequency. It comes in a 3 × 3 mm WDFN-10L package with an exposed ground pad.

The [RT8125E datasheet](https://www.richtek.com/assets/product_file/RT8125E/DS8125E-00.pdf) gives the package diagram, functional pin descriptions, and a reference circuit. The pin numbers below are for **RT8125E** specifically; other RT8125 suffixes require their own datasheets.

## Pinout (top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `BOOT` | Bootstrap supply for the high-side gate driver; connect a capacitor to `PHASE`. |
| 2 | `UGATE` | High-side N-MOSFET gate drive. |
| 3 | `PHASE` | Switching node, high-side driver return, and current-sense input. |
| 4 | `LGATE/OCSET` | Low-side N-MOSFET gate drive and current-limit programming. |
| 5 | `VCC` | 4.5–13.2 V controller supply; bypass close to ground. |
| 6 | `FB` | Output-voltage feedback from a resistor divider. |
| 7 | `EN` | Enable control input. |
| 8 | `PGOOD` | Open-drain power-good indicator; add a pull-up. |
| 9 | `REFIN` | Reference input for the regulation point. |
| 10 | `REFOUT` | Approximately 0.8 V reference output. |
| Exposed pad | `GND` | Ground and thermal connection; solder to a ground plane. |

## Connecting a buck stage

Connect `UGATE` to the high-side MOSFET gate and `LGATE/OCSET` to the low-side gate. `PHASE` joins the high-side source, low-side drain, and inductor input. Place a bootstrap capacitor between `BOOT` and `PHASE`; the datasheet reference circuit uses 0.1 µF. Decouple `VCC` to the exposed ground pad near the device. Route the output divider to `FB` away from the switch node and gate-drive traces.

`LGATE/OCSET` also senses a resistor to ground to program the over-current threshold. `REFIN` can be adjusted relative to `REFOUT` to change the reference; follow the datasheet's reference and current-limit design guidance for the chosen MOSFETs and output voltage. `PGOOD` is open drain and needs a pull-up to a suitable logic rail.
