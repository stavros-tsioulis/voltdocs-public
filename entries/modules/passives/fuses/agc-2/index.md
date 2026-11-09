## Overview

The **AGC-2-R** is Eaton Bussmann's **2 A fast-acting 3AG glass cartridge fuse**. It has a 6.3 mm diameter by 32 mm long tube with metal end caps and is installed in a compatible 3AG holder. The **2** in the part number is its current rating; AGC-1 and AGC-5 are separate ratings, and smaller GMA cartridges are a different size.

## Quick reference

| Parameter | Value |
|---|---|
| Rated current | 2 A |
| Rated voltage | 250 V AC |
| AC interrupting rating | 100 A at 250 V AC; consult the sheet for other test voltages |
| Typical cold resistance | 0.063 Ω, measured at less than 10% of rated current |
| Typical melting I²t | 17.52 A²s under Eaton's stated test conditions |
| Typical voltage drop | 0.199 V at rated current and 25 °C |
| Body | 6.3 × 32 mm glass 3AG cartridge |

## Behavior and installation

Fit the cartridge between the clips of a properly rated holder **in series** with the circuit. The fuse is nonpolarized. Eaton's AGC series opening table states at least four hours at 100% of rated current, at most 60 minutes at 135%, and at most 120 seconds at 200%. These are time-current limits, so a 2 A fuse is not expected to open immediately at 2.01 A.

A fuse is a **one-time disconnect**: replace it after it opens. Investigate the fault before replacement and use the same current, voltage, speed, size, and interrupting rating. Do not choose a substitute solely because it fits the holder. The 100 A interrupting figure at 250 V AC must exceed the prospective fault current at that location; use an appropriately rated protective device where a higher fault current is possible.

The datasheet gives **AC** voltage and interrupt ratings for this part. Do not infer a DC rating from the 250 V AC value; use a fuse with a stated DC rating for DC circuits. Enclose live holder contacts and follow the circuit's isolation requirements.

## Source

- [Eaton AGC fast-acting glass fuse datasheet](https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/data-sheet/eaton-agc-fast-acting-glass-tube-fuses-data-sheet.pdf), AGC-2-R product row, time-current limits, construction, and size.
