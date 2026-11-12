## Overview

The **TPS7333QD** is the SOIC-8 version of TI's fixed **3.3 V, 500 mA** low-dropout regulator with an integrated output-voltage supervisor. Its active-low `RESET` output stays low during undervoltage and releases after a typical **200 ms** recovery delay. `EN` is an **active-low** enable input: drive it low to run the regulator and high to enter sleep mode.

## Quick reference

| | |
|---|---|
| **Output** | Fixed 3.3 V, up to 500 mA |
| **Package** | SOIC-8 (`QD`); the family also offers PDIP-8 |
| **Enable** | Active low |
| **Reset** | Active-low open-drain output with typical 200 ms release delay |
| **Sense** | Connect to the regulated output; remote sensing is possible with careful routing |

## Pinout (SOIC-8, top view)

```
         ┌─────────────┐
    GND ─│ 1         8 │─ RESET
     EN ─│ 2         7 │─ SENSE
     IN ─│ 3         6 │─ OUT
     IN ─│ 4         5 │─ OUT
         └─────────────┘
```

| Pin | Name | Function |
|---|---|---|
| 1 | `GND` | Ground reference |
| 2 | `EN` | Active-low enable: low operates the regulator; high enters low-current sleep |
| 3, 4 | `IN` | Unregulated supply inputs; connect both pins |
| 5, 6 | `OUT` | Regulated 3.3 V outputs; connect both pins |
| 7 | `SENSE` | Output-voltage feedback sense; normally tie to OUT near the device |
| 8 | `RESET` | Active-low open-drain reset output; add an external pull-up |

## Connection notes

- Connect `SENSE` to the regulated output. TI allows remote sensing at a critical load, but the trace must avoid noise pickup; a noisy sense trace can disturb regulation.
- Provide the input and output capacitors recommended in the TI datasheet for the selected load and layout. The output capacitor's characteristics affect stability.
- `RESET` is an open-drain signal. Pull it up to a suitable logic rail; it becomes inactive only after the output has recovered and its delay has expired.
- If enable switching is unnecessary, hold `EN` low so the regulator remains on.

[Source: TI TPS73 family datasheet](https://www.ti.com/lit/ds/symlink/tps73.pdf)
