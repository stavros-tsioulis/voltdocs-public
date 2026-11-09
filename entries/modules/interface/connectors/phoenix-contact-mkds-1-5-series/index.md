## Overview

MKDS 1,5 is a Phoenix Contact **fixed PCB terminal block** family. The wire is secured by a screw connection with a tension sleeve, while the solder pins mount to the board. There is no removable mating plug in this MKDS construction. The original draft mixed it with PT 1,5/2-5,0-H, which Phoenix lists as a *different* fixed PCB terminal family.

## Quick reference

| Parameter | MKDS 1,5 example |
|---|---|
| Connection | Screw clamp to wire; solder pins to PCB |
| Pitch | 5.0 or 5.08 mm variants; match the board footprint |
| Nominal conductor cross section | 1.5 mm² |
| Example rating | MKDS 1,5/5 (1715187): 17.5 A nominal, 400 V nominal; insulation-coordination rating depends on category |
| Example wire range | AWG 26–14 for the cited five-position part |

## Selection and assembly

Choose the number of positions, pitch, wire-entry direction, and exact order number from the Phoenix drawing. Match PCB drill and copper dimensions to that order number. Prepare each wire to the datasheet strip length, tighten to its specified torque, and inspect for stray strands. Use the product’s rating and derating information together with the PCB trace and conductor capacity; do not transfer the 1715187 figures to every MKDS variant.

## Common mistakes

- Ordering a pluggable header and expecting it to mate with MKDS 1,5.
- Treating 5.0 and 5.08 mm pitches as the same PCB footprint.
- Assuming the terminal block rating makes thin board traces safe at the same current.

## Sources

- [Phoenix Contact MKDS 1,5/5 datasheet](https://www.phoenixcontact.com/gb/products/1715187/pdf)
- [Phoenix Contact PT 1,5/2-5,0-H product page](https://www.phoenixcontact.com/en-us/products/printed-circuit-board-terminal-pt-15-2-50-h-1935161)
