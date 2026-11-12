## Overview

The **Coilcraft MSS1038-103NLC** is a **10 µH shielded surface-mount power inductor** with a ferrite drum core. Its two solder contacts are the ends of one nonpolarized winding. Coilcraft lists a 10.2 × 10.0 mm footprint and 3.8 mm height for the MSS1038 body. The imported draft called this part `MSS1038-103ML`; Coilcraft's current 10 µH catalog row and product page identify **MSS1038-103NLC** with a **±30%** tolerance. Check any physical part marked differently against its own specification.

## Quick reference

| Parameter | Value | Coilcraft condition |
|---|---:|---|
| Inductance | 10 µH ±30% | 100 kHz, 0.1 V RMS |
| Maximum DC resistance | 35 mΩ | 25 °C |
| Typical self-resonant frequency | 29 MHz | Manufacturer measurement |
| Saturation current, 10% drop | 3.0 A | DC bias at 25 °C |
| Saturation current, 20% drop | 3.9 A | DC bias at 25 °C |
| RMS current, 40 °C rise | 4.1 A | From 25 °C ambient |
| Maximum operating voltage | 400 V | Manufacturer series rating |
| Ambient range | −40 to +85 °C | With 40 °C-rise RMS current |
| Maximum part temperature | 125 °C | Ambient plus self-heating |

## Design and layout

Place the winding in series with the converter or filter path. Check **peak current** against the chosen inductance-drop criterion, and **RMS current** against heating. A 3.0 A peak corresponds to about 10% loss of inductance; 4.1 A is only a reference point for 40 °C temperature rise under Coilcraft's conditions. Switching core loss, copper traces, and ambient temperature can change the result in a real design.

Use Coilcraft's recommended land pattern and verify that the assembled part stays within 125 °C. The shield helps reduce magnetic coupling, but keep sensitive traces away from the inductor where practical. The 400 V operating value is not a guarantee that the whole converter is safe at 400 V; evaluate insulation and circuit requirements separately.

## Sources

- [Coilcraft MSS1038 datasheet](https://www.coilcraft.com/getmedia/3e03a7b4-3b1d-4f31-b1f3-e7c621695ac0/mss1038.pdf), 10 µH row, definitions, temperature, and footprint.
- [Coilcraft MSS1038-103 product page](https://www.coilcraft.com/en-us/products/power/high-voltage-inductors/mss-mos-%281%29/mss1038/mss1038-103/), current order code and rating row.
