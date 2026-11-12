## Overview

The **Bourns RLB0812-473KL** is a radial-lead ferrite-core inductor with a **47 mH** winding. Its high inductance comes with 162 Ω maximum DC resistance and a 16 mA maximum rated DC current. It suits low-current choke and filtering work where those limits and its self-resonant frequency fit the circuit. The `473` value code means 47,000 µH; the nearby `RLB0812-470KL` is the separate 47 µH part.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Inductance | 47,000 µH (47 mH) ±10% | Bourns catalog row |
| Q | 60 reference | 0.0796 MHz test frequency |
| Self-resonant frequency | 0.10 MHz minimum | Bourns catalog row |
| DC resistance | 162 Ω maximum | Bourns catalog row |
| Rated DC current | 16 mA maximum | Up to 20 °C temperature rise at rated current |
| Operating temperature | −40 to +125 °C | Series rating |
| Body dimensions | 6.7 ±0.5 mm diameter; 10.0 ±1.0 mm height | RLB0812 outline |

## Using this part

The two radial leads are the ends of one nonpolarized winding. Place it in series with the low-current path to be filtered. Keep the operating frequency below the part's self-resonant frequency when relying on inductive behavior; check the circuit response near resonance. The 162 Ω maximum winding resistance can cause a substantial voltage drop even at milliamp currents. At 16 mA and 162 Ω, the worst-case DC drop is about 2.6 V, so verify the available voltage headroom.

Confirm the **47 mH**, **16 mA**, and **0.10 MHz minimum SRF** ratings against the intended circuit. This part is unsuitable for the high-current buck-converter use claimed by the earlier draft.

## Sources

- [Bourns RLB series datasheet](https://www.bourns.com/docs/product-datasheets/rlb.pdf), RLB0812 dimensions, `RLB0812-473KL` electrical row, and rated-current temperature-rise note.
