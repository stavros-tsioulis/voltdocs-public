## Overview

The **CD4553 / MC14553B** counts input pulses across three decimal digits and presents the selected digit on a shared four-bit BCD bus. Its three active-low digit-select outputs identify the units, tens, and hundreds digits. An internal scan oscillator sequences the digits, reducing the display wiring needed with a BCD-to-seven-segment decoder.

The [onsemi MC14553B datasheet](https://www.futurlec.com/Datasheet/CD4000/CD4553.pdf) documents the 16-pin PDIP and SOIC versions used for the pinout below.

## Pinout (PDIP-16 / SOIC-16, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `DS2` | Active-low tens digit select. |
| 2 | `DS1` | Active-low units digit select. |
| 3 | `C1B` | Scan-oscillator capacitor terminal. |
| 4 | `C1A` | Scan-oscillator capacitor terminal; can accept an external scan clock. |
| 5–7 | `Q3`, `Q2`, `Q1` | Multiplexed BCD output bits 3 to 1. |
| 8 | `VSS` | Ground reference. |
| 9 | `Q0` | Multiplexed BCD output bit 0. |
| 10 | `LE` | Latch enable; high holds the displayed count. |
| 11 | `DIS` | Clock disable; high stops counting while retaining the count. |
| 12 | `CLOCK` | Count input; counters advance on the falling edge. |
| 13 | `MR` | Active-high master reset of the counters and scan circuit. |
| 14 | `O.F.` | Overflow pulse output, one pulse per 1,000 input counts. |
| 15 | `DS3` | Active-low hundreds digit select. |
| 16 | `VDD` | Positive supply. |

## Using the counter

Connect a capacitor between pins 3 and 4 to set the scan frequency, or drive pin 4 with an external scan clock. Connect `Q0`–`Q3` to a BCD decoder and use `DS1`–`DS3` to enable the corresponding digit drivers. The BCD bus changes with the selected digit, so a display circuit must use the digit-select signals as well as the BCD bits.

Hold `MR` low for counting and pulse it high to reset. Hold `DIS` low to pass count pulses. Drive `LE` high to freeze the value presented by the output latches while the counters may continue to run. Connect unused logic inputs to a defined logic level; do not leave them floating.
