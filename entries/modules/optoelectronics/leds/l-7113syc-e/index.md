## Overview

The Kingbright **L-7113SYC-E** is a water-clear, super-bright yellow LED in a **5 mm** T-1¾ through-hole body. This entry uses Kingbright's part-specific **December 2002** datasheet; the `-E` intensity bin is different from later `-J3` and `-H` variants, so do not substitute their optical ratings.

## Quick reference

| Parameter | Value |
|---|---|
| Dominant wavelength | 595 nm typical at 20 mA |
| Luminous intensity | 1300 mcd minimum, 1600 mcd typical at 20 mA |
| Viewing angle | 20° full angle at half intensity |
| Forward voltage | 2.0 V typical, 2.5 V maximum at 20 mA |
| Maximum DC forward current | 30 mA at 25 °C |
| Maximum reverse voltage | 5 V |
| Operating/storage temperature | −40 °C to +85 °C |

## Polarity and wiring

The cathode is explicitly marked in the package drawing; the opposite lead is the anode. Put a current-limiting resistor in series and check polarity before soldering, especially if leads have been trimmed.

For a 5 V supply and 10 mA target, `(5 V − 2.0 V) / 0.010 A = 300 Ω`; a 330 Ω resistor gives approximately 9 mA at the typical forward voltage. Recalculate for voltage tolerance and brightness needs. The 30 mA DC limit is a maximum at 25 °C, not a target. If a microcontroller pin drives the LED, check its output-current limit.

## Mounting notes

The package drawing gives 2.54 mm lead spacing. Avoid applying force at the epoxy body and observe the datasheet's 260 °C, 5-second soldering limit specified 2 mm below the package base. The archived 2002 document is the available part-specific source; verify current sourcing and any later revision before a new production design.

## Source

- [Kingbright L-7113SYC-E datasheet, DSAC1511 Rev. V.1](https://datasheet.datasheetarchive.com/originals/library/Datasheets-UD8/DSARS0026113.pdf), manufacturer-authored archived copy.
