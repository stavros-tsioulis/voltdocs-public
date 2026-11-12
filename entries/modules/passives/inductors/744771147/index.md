## Overview

**744771147** is a Würth Elektronik **WE-PD 1260 shielded surface-mount power inductor** with a nominal **47 µH** winding. It can serve as the energy-storage inductor in a suitable switching converter or as a series filter choke. It has two winding terminals and no required current direction. The marking dot identifies the **start of winding** for orientation, which can matter in noise-sensitive layouts even though a single inductor is not electrically polarized.

## Quick reference

| Parameter | Value | Datasheet condition |
|---|---:|---|
| Inductance | 47 µH ±20% | 100 kHz, 250 mV |
| Rated current | 2.4 A | 40 K temperature rise |
| Performance rated current | 4.1 A | 40 K rise on specified Class C test board |
| Saturation current, 10% drop | 2.6 A typical | Inductance change below 10% |
| Saturation current, 30% drop | 3.4 A typical | Inductance change below 30% |
| DC resistance | 64 mΩ typical, 77 mΩ maximum | 20 °C |
| Self-resonant frequency | 9.2 MHz typical | Small-signal measurement |
| Maximum DC operating voltage | 120 V | Manufacturer specification |
| Body | 12.0 × 12.0 mm nominal, 6.0 mm maximum height | See outline tolerances |

## Design and layout

Choose the inductor from the converter's ripple-current waveform. Check both **RMS current and peak current**: the 2.4 A rating concerns heating in the manufacturer's test conditions, while 2.6 A is a typical peak-current point for 10% inductance loss. The 4.1 A performance rating uses a specified heavy-copper test board and should not be assumed for every PCB. Estimate copper loss with the winding DCR, then account for core loss and ambient temperature.

Use the manufacturer's two-pad land pattern. The drawing warns against vias and sensitive traces beneath the component. Leave clearance around the shielded body and verify the finished converter's temperature and inductance at peak current. Avoid using this 47 µH part at frequencies near its 9.2 MHz self-resonance as though it were an ideal inductor.

## Source

- [Würth Elektronik 744771147 datasheet](https://www.we-online.com/components/products/datasheet/744771147.pdf), electrical table, outline, land pattern, and winding mark.
