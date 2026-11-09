## Overview

Littelfuse FBMOV parts are industrial, high-energy terminal MOV assemblies for surge-protection equipment. Each combines an MOV with an integrated thermal disconnect and series surge fuse. The **M** version also provides a monitor lead to indicate disconnection of the MOV path. This is a family of voltage variants, not one fixed-voltage part.

## Quick reference

| Parameter | Series rating |
|---|---|
| Maximum continuous AC voltage | 115–750 V RMS, by part number |
| Peak pulse current | 40 kA, 8/20 µs |
| Single-pulse energy | 340–1,340 J, by part number |
| Operating ambient temperature | −55 to +85 °C |
| Lead configuration | Three terminals on M-suffix parts |

## Terminals

| Terminal | Function |
|---|---|
| 1 | Main surge terminal at one end of the assembly. |
| 2 | Main surge terminal at the other end of the assembly. |
| 3 | Monitor lead for detecting disconnection of the MOV path. |

The main terminals form the surge path across the protected conductors. Terminal 3 is a status connection, not a third surge terminal. Consult the manufacturer's internal schematic and monitoring example when designing the indicator circuit.

## Selection

The number between **FBMOV** and **M** identifies the part's maximum continuous AC RMS voltage; for example, FBMOV275M is the 275 V member. Check the exact member's AC/DC voltage, clamping voltage, energy rating and mounting requirements. The integrated disconnects address defined abnormal-overvoltage and fault-current tests; system-level coordination still depends on the full surge-protection device.

## Common mistakes

- Treating the family name as one fixed-voltage part.
- Drawing a two-terminal pinout for an **M** part.
- Using terminal 3 as a protective conductor or load-current terminal.
- Treating pulse surge ratings as continuous-current ratings.

## Source

- [Littelfuse FBMOV series datasheet](https://www.littelfuse.com/data/en/data_sheets/littelfuse_mov_fbmov.pdf)
