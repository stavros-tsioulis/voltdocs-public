## Overview

The **FT50-43** is an unwound Fair-Rite **43-material ferrite toroid**. The corresponding Fair-Rite catalog part is **5943000301**. It has no factory winding or electrical terminals: its inductance, impedance, current handling, and connections depend on the wire and number of turns added by the builder.

## Quick reference

| Core property | Value | Note |
|---|---:|---|
| Outside diameter | 12.70 ±0.25 mm | Fair-Rite A dimension |
| Inside diameter | 7.15 ±0.20 mm | Fair-Rite B dimension |
| Height | 4.90 −0.25 mm | Fair-Rite C dimension |
| Inductance factor, A_L | 440 nH/turn² ±20% | Fair-Rite test at 10 kHz |
| Initial material permeability | 800 reference | 43 material, low flux |

## Winding and selection

For a **single low-signal winding**, estimate inductance as **L ≈ A_L × N²**, with N equal to the number of turns through the center. For example, a 10-turn winding has an initial estimate of **44 µH** before frequency, bias, and winding parasitics are considered. This is a core parameter, not a finished-inductor specification.

This size can hold a small RF transformer or common-mode choke winding. Check that the chosen wire and insulation fit the 7.15 mm nominal opening before selecting a turn count. Winding polarity and terminal names belong to the finished winding, so this bare core has no pinout. Material 43 is used for EMI suppression and inductive parts, but loss and impedance change with frequency. Measure the assembled component under representative operating conditions.

## Sources

- [Fair-Rite 5943000301 product data](https://fair-rite.com/product/toroids-5943000301/), mechanical dimensions, A_L test, and material characteristics.
