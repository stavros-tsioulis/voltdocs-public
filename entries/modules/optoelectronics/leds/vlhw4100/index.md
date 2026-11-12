## Overview

The Vishay **VLHW4100** is a white InGaN LED with a clear, untinted **3 mm** lens. Its ±22.5° half-intensity angle makes it useful for front-panel indicators and light guides. It is a bare LED, so a resistor or constant-current driver must limit the forward current.

## Quick reference

| Parameter | Value |
|---|---|
| Luminous intensity at 20 mA | 4500 mcd minimum, 7150 mcd typical, 11,250 mcd maximum |
| Forward voltage at 20 mA | 2.8 V minimum, 3.2 V typical, 3.8 V maximum |
| Viewing angle | ±22.5° half-intensity angle (45° full) |
| Maximum DC forward current | 25 mA at 25 °C |
| Maximum reverse voltage | 5 V |
| Operating temperature | −40 °C to +85 °C |
| Nominal lead spacing | 2.54 mm |

## Polarity and wiring

The datasheet's package drawing marks the long lead **A** (anode) and the short lead **C** (cathode). Check the actual package before soldering, especially after the leads are cut. Put a current-limiting resistor in series with either lead.

At 5 V with a 10 mA target and the typical 3.2 V forward voltage, `(5 V − 3.2 V) / 0.010 A = 180 Ω`. This is an illustrative starting point; choose the resistor using supply tolerance, the 2.8–3.8 V forward-voltage spread, brightness needs, and the drive pin's current rating. The 25 mA rating is a maximum at 25 °C, not a normal operating target. Avoid reverse bias beyond 5 V.

## Mechanical and handling notes

The nominal 3 mm body and 2.54 mm lead spacing distinguish this part from 5 mm white LEDs. The datasheet specifies a 2 kV ESD withstand level; use normal handling precautions and avoid bending leads at the body.

## Source

- [Vishay VLHW4100/VLHW4101-YLWU datasheet, Rev. 1.3](https://www.hkjdwchip.com/image/files/vishaysemiconductoroptodivision-vlhw4100-datasheets-3937.pdf), including package drawing and electrical/optical tables.
