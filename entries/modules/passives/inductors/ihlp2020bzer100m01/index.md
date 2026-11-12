## Overview

The **Vishay Dale IHLP2020BZER100M01** is a **10 µH magnetically shielded, low-profile surface-mount power inductor** in a 2020 body. Vishay lists DC-DC converters and power-line filtering among uses for the family. The two solder terminals connect one winding, so it has no electrical polarity.

## Quick reference

| Parameter | Value | Datasheet definition |
|---|---:|---|
| Inductance | 10 µH ±20% | 100 kHz, 0.25 V, 0 A DC bias |
| Typical DC resistance | 184 mΩ | 25 °C |
| Maximum DC resistance | 199 mΩ | 25 °C |
| Typical heat-rating current | 2.3 A | About 40 °C temperature rise |
| Typical saturation current | 4.0 A | About 20% inductance reduction |
| Typical self-resonant frequency | 20 MHz | Small-signal characteristic |
| Rated voltage across inductor | 50 V | Manufacturer limit |
| Body | 5.18 × 5.18 × 2.0 mm | See outline and land pattern |
| Operating temperature | −55 to +125 °C | Part temperature includes self-heating |

## Design and layout

Check **RMS current for heat** and **peak current for inductance loss** separately. The 2.3 A and 4.0 A values are typical test points, not interchangeable current limits. In a switching converter, copper loss from the winding DCR and core loss both contribute to heating; verify the actual part temperature stays below 125 °C at worst-case ambient and ripple. At this inductance, the DCR may cause a meaningful efficiency loss compared with a larger inductor.

Use the specified two-pad footprint and allow enough copper for heat spreading. Compare the converter's transient and ripple-current requirements with the 20% saturation point. Do not treat the 50 V rating across the winding as a power-supply input-voltage rating without analyzing the waveform across the inductor.

## Source

- [Vishay IHLP-2020BZ-01 datasheet](https://www.vishay.com/docs/34253/ihlp-2020bz-01.pdf), `IHLP2020BZE_R100M01` family row and ER packaging, current definitions, voltage, and dimensions.
