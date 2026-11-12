## Overview

The **Eaton DR127-100-R** is a **10 µH shielded drum-core surface-mount power inductor**. Eaton lists DC-DC converters, buck and boost stages, and filtering among uses for the DR family. Its two pads connect one winding and are electrically nonpolarized. The `-R` suffix denotes the RoHS-compliant ordering variant.

## Quick reference

| Parameter | Value | Meaning |
|---|---:|---|
| Rated inductance | 10 µH | Open-circuit tolerance ±20% |
| Typical open-circuit inductance | 10.47 µH | 100 kHz, 0.25 V RMS, no DC bias |
| RMS current | 6.04 A | Approximate 40 °C rise without core loss |
| Peak saturation current | 11.2 A | Approximate 30% inductance roll-off at 20 °C |
| Typical DC resistance | 17.2 mΩ | At 20 °C |
| Typical volt-microsecond value | 17.5 V·µs | Eaton's 100 kHz core-loss test condition |
| Body | 12.5 × 12.5 mm maximum, 8.0 mm maximum height | DR127 outline |
| Operating temperature | −40 to +125 °C | Ambient plus self-heating |

## Design and layout

Place the winding in series with the converter or filter path. Size it for **both RMS and peak current**. Eaton's 6.04 A figure is a heating criterion measured without core loss; switching operation can add core loss. The 11.2 A figure is a peak-current point where inductance has already fallen by about 30%, so choose margin according to the converter's allowable ripple and transient behavior.

Use Eaton's DR127 pad layout rather than copying a visually similar part's footprint. Evaluate copper loss from the 17.2 mΩ typical DCR and verify the actual PCB and ambient temperature keep the part within its thermal limit. The inductor's shield reduces stray magnetic field but does not eliminate coupling into nearby sensitive circuitry.

## Source

- [Eaton DR shielded drum-core inductor datasheet](https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/data-sheet/eaton-dr-high-power-density-high-efficiency-shielded-drum-core-power-inductors-data-sheet.pdf), DR127-100-R row, measurement definitions, dimensions, and recommended pads.
