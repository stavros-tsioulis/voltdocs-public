## Overview

The **Bourns SRR1260-101M** is a magnetically shielded surface-mount power inductor with a single, nonpolarized **100 µH** winding. Its ferrite construction and approximately 12.5 × 12.5 × 6.0 mm body suit converter input/output filtering and other power-supply paths when the current ratings fit.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Inductance | 100 µH ±20% | Measured at 1 kHz, 0.1 V |
| DC resistance | 180 mΩ maximum | Bourns catalog row |
| RMS current | 1.70 A maximum | 40 °C temperature rise at rated RMS current |
| Saturation current | 1.70 A typical | Approximately 25% inductance drop |
| Self-resonant frequency | 6.07 MHz typical | Bourns catalog row |
| Operating temperature | −40 to +125 °C | Includes temperature rise |
| Body size | 12.5 ±0.3 × 12.5 ±0.3 × 6.0 ±0.5 mm | Series outline |

## Design and layout

Connect its two solder contacts in series with the converter or filter path; the winding has no polarity. Check the **RMS current** against heating and the **peak current** against loss of inductance under DC bias. The two 1.70 A values describe different limits: the saturation figure is typical, while the RMS figure is the specified thermal rating. Leave margin for ripple current, switching loss, and a hot enclosure. Use Bourns' recommended footprint and keep the assembled part within the +125 °C operating limit.

## Sources

- [Bourns SRR1260 series datasheet](https://www.bourns.com/docs/product-datasheets/srr1260.pdf), `SRR1260-101M` electrical row, current definitions, and mechanical outline.
