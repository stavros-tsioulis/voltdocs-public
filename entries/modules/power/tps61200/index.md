## Overview

The **TPS61200** is a Texas Instruments adjustable-output synchronous boost converter in a 3 × 3 mm VSON-10 package. Its input operating range is 0.3–5.5 V after startup; TI specifies a 0.5 V minimum startup voltage. The adjustable output range is 1.8–5.5 V. When input voltage reaches or exceeds the selected output, the device automatically enters down-conversion mode.

Output current depends on both input and output voltage. TI lists **300 mA at 3.3 V from at least 2.4 V input**, and **600 mA at 5 V from at least 3 V input**. The related TPS61201 and TPS61202 have fixed 3.3 V and 5 V outputs, respectively. See the [TI TPS6120x datasheet](https://www.ti.com/lit/ds/symlink/tps61200.pdf) for the operating curves and component choices.

## Pinout (VSON-10, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `VAUX` | Auxiliary supply for the control stage; bypass to `GND`. |
| 2 | `VOUT` | Regulated output; connect output capacitor. |
| 3 | `L` | Switch node; connect the inductor from `VIN`. |
| 4 | `PGND` | Power ground and high-current return. |
| 5 | `VIN` | Input supply; bypass close to `PGND`. |
| 6 | `EN` | High enables; low disables. Do not leave floating. |
| 7 | `UVLO` | Undervoltage-lockout input; tie to `VAUX` if unused. |
| 8 | `PS` | Low enables Power Save; high disables it. Do not leave floating. |
| 9 | `GND` | Control and logic ground. |
| 10 | `FB` | Feedback divider input for TPS61200; tie to `VOUT` for fixed-output variants. |
| Exposed pad | `PGND` | Solder to the PCB and connect to power ground. |

## Basic connection

Connect an inductor between `VIN` and `L`; connect the output capacitor from `VOUT` to `PGND`. Place an input capacitor from `VIN` to `PGND` and a 0.1 µF ceramic capacitor from `VAUX` to `GND`, close to the IC. For the adjustable TPS61200, connect a divider from `VOUT` to ground with its midpoint at `FB`; the nominal feedback reference is 0.5 V.

Drive `EN` and `PS` to defined logic levels. If external undervoltage lockout is unnecessary, connect `UVLO` to `VAUX`, as TI directs. Keep the inductor, switching node, and power-ground return compact; use the datasheet layout example when choosing a PCB layout.
