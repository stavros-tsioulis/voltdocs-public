## Overview

The HF115F/005-1ZS3 is a Hongfa through-hole power relay with a 5 V DC coil and one changeover contact (SPDT, 1 Form C). The **1ZS3** suffix specifies a one-pole, 16 A, 5 mm pinning version with a plastic-sealed body. It is an eight-terminal package. It should not be treated as a footprint-equivalent substitute for smaller five-pin relay families without checking the drawing.

## Quick reference

| Parameter | Value |
|---|---|
| Coil | 5 V DC; 62 Ω ±10% at 23 °C; approximately 400 mW |
| Nominal coil current | About 80.6 mA (5 V / 62 Ω) |
| Pickup voltage | 3.5 V maximum at 23 °C |
| Dropout voltage | 0.5 V minimum at 23 °C |
| Contact form | 1 Form C: COM–NC at rest, COM–NO when energized |
| Resistive contact rating | 16 A at 250 VAC for version 3; check the approval and load conditions |
| Body / PCB style | About 29.0 × 12.7 × 15.7 mm; eight through-hole terminals, 5 mm pinning |

## Contact and terminal functions

| Function | Meaning |
|---|---|
| COIL A, COIL B | Ends of the nonpolarized 5 V coil |
| COM pair | Two terminals belonging to the moving common contact |
| NC pair | Two terminals of the normally closed contact |
| NO pair | Two terminals of the normally open contact |

The 16 A, 1 Form C variant uses paired solder terminals on the contact side. Terminals in each pair are the same electrical node; include the specified pad pattern and copper sizing for the intended current. The pinout below identifies the eight functional terminals, but it is **not a dimensioned PCB footprint**. Use Hongfa's **bottom-view 5 mm, 1-pole, 16 A, 1 Form C** drawing to position pads.

## Drive and wiring

Drive the coil from a 5 V rail through a transistor or relay driver able to sink about 81 mA. Put a flyback diode across the DC coil with its cathode at the positive supply; this slows release, so check timing if fast opening matters. The coil does not have an internal diode in this standard code. Connect the supply side of a switched circuit to COM and choose NO for a load that turns on only when the coil is energized, or NC for the opposite state.

## Limits and selection

- Hongfa lists 15 ms maximum operate time and 8 ms maximum release time at rated coil voltage. The operating range is −40 °C to +85 °C.
- The 16 A figure is for a resistive AC load. The sheet's 440 VAC / 300 VDC figures are maximum switching voltages, not permission to switch 16 A at those voltages. Use the load-specific ratings and endurance curves for DC, inductive, motor, or lamp loads.
- Dielectric test rating between coil and contacts is 5000 VAC for one minute; maintain the required spacing and insulation in the finished assembly.
- The **005** coil code and **3** contact version matter. Do not copy a 12 V coil value or the lower 12 A version's footprint.

## Sources

- [Hongfa HF115F manufacturer datasheet](https://www1.futureelectronics.com/doc/Hongfa/HF115F-012-1ZS3A.pdf), coil data, ordering code, ratings, and bottom-view layouts. This family sheet is hosted by Future Electronics; the URL name includes a different coil variant, so use the 005 row for this part.
- [Exact HF115F/005-1ZS3 listing](https://www.lcsc.com/product-detail/Power-Relays_HF-Xiamen-Hongfa-Electroacoustic-HF115F-005-1ZS3_C9225.html), confirming the eight-terminal 5 V version and 16 A rating.
