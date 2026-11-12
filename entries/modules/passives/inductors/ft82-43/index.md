## Overview

The **FT82-43** is an unwound Fair-Rite **43-material ferrite toroid**. The corresponding Fair-Rite catalog part is **5943000601**. It has no factory winding or electrical terminals: its inductance, impedance, current handling, and connections depend on the wire and number of turns added by the builder.

## Quick reference

| Core property | Value | Note |
|---|---:|---|
| Outside diameter | 21.00 ±0.35 mm | Fair-Rite A dimension |
| Inside diameter | 13.20 ±0.30 mm | Fair-Rite B dimension |
| Height | 6.35 ±0.25 mm | Fair-Rite C dimension |
| Inductance factor, A_L | 470 nH/turn² ±20% | Fair-Rite test at 10 kHz |
| Initial material permeability | 800 reference | 43 material, low flux |

## Winding and selection

For a **single low-signal winding**, estimate inductance as **L ≈ A_L × N²**, with N equal to the number of turns through the center. For example, a 10-turn winding has an initial estimate of **47 µH** before frequency, bias, and winding parasitics are considered. This is a core parameter, not a finished-inductor specification.

The larger window gives more winding space than FT37 or FT50 sizes. Wind and test a choke or broadband transformer for its actual frequency and power; the core alone carries no fixed wattage rating. Winding polarity and terminal names belong to the finished winding, so this bare core has no pinout. Material 43 is used for EMI suppression and inductive parts, but loss and impedance change with frequency. Measure the assembled component under representative operating conditions.

## Sources

- [Fair-Rite 5943000601 product data](https://fair-rite.com/product/toroids-5943000601/), mechanical dimensions, A_L test, and material characteristics.
