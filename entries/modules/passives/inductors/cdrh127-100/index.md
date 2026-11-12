## Overview

The **Sumida CDRH127NP-100MC** is a magnetically shielded, ferrite-core surface-mount power inductor. It provides a single, nonpolarized 10 µH winding for converter and power-filter circuits. The body is at most 12.3 × 12.3 × 8.0 mm. The abbreviated entry name `CDRH127-100` refers to this specific 10 µH catalog variant.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Inductance | 10 µH ±20% | Measured at 1 kHz |
| DC resistance | 21.6 mΩ maximum; 16.0 mΩ typical | 20 °C |
| Saturation current | 7.6 A specified; 9.5 A typical | Inductance decreases 25% at 20 °C |
| Temperature-rise current | 6.3 A | 40 °C coil rise from 20 °C ambient |
| Operating temperature | −40 to +100 °C | Includes self-heating |
| Body size | 12.3 × 12.3 × 8.0 mm maximum | Length × width × height |

## Design and layout

Connect either solder terminal to the supply side; the winding has no polarity. Check **peak current** against the saturation figure and **RMS current** against the temperature-rise figure. The 6.3 A heating limit is lower than the 7.6 A saturation threshold, so heating can govern a continuous-current design. Allow for switching losses and the actual ambient temperature when checking the +100 °C operating limit.

Follow Sumida's land pattern and keep vias and traces out of the restricted area beneath the coil. The magnetic shield reduces stray flux, but layout near sensitive analog nodes still matters.

## Sources

- [Sumida CDRH127 datasheet](https://products.sumida.com/products/pdf/CDRH127%20(en).pdf), `CDRH127NP-100MC` row, current definitions, dimensions, and land pattern.
