## Overview

**FTSH** and **SHF** are Samtec 1.27 mm (0.050 inch) double-row header families. FTSH is a micro header offered with several lead styles and optional shrouds. SHF is a shrouded IDC header intended for compatible FFSD/FFTP ribbon-cable assemblies. Similar pitch does not make every FTSH and SHF variant a direct mate; check the exact ordering options and cable assembly.

## Quick reference

| Family | Mechanical role | Selection points |
|---|---|---|
| FTSH | Fine-pitch double-row micro header | Post length, lead style, shroud/key option, mating socket |
| SHF | Shrouded double-row IDC header | Position count, tail style, FFSD/FFTP cable option |

Both families use 1.27 mm pitch. Position count, mounting style, plating, current rating, and PCB footprint depend on the selected part. Neither family defines JTAG, SWD, power, or other signal functions on its own.

## Selection and wiring

Choose the cable or board mate first, then verify its listed mateability against the complete FTSH or SHF ordering number. Check for strain-relief and shroud options; Samtec distinguishes SHF from variants that mate with FFSD assemblies with strain relief. Verify the keying and pin-1 marking on the manufacturer print before assigning circuit signals.

For a debug header, use the target interface's pin map and voltage requirements. The familiar Arm 10-pin Cortex Debug connector has a specific 1.27 mm arrangement, but it should not be applied to every 1.27 mm header.

## Sources

- [Samtec FTSH catalog drawing](https://suddendocs.samtec.com/catalog_english/ftsh_th.pdf), micro-header options and mates.
- [Samtec SHF/ESHF catalog drawing](https://suddendocs.samtec.com/catalog_english/shf.pdf), shrouded IDC options and strain-relief caveat.
