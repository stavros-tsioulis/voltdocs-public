## Overview

The Kingbright **L-53YD** is a yellow GaAsP/GaP indicator LED in a **5 mm T-1¾ through-hole package** with a yellow diffused lens. The previous draft described a 3 mm package; the part-specific Kingbright datasheet specifies 5 mm. It is a bare LED and needs external current limiting.

## Quick reference

| Parameter | Value |
|---|---|
| Emission | Yellow; 588 nm typical dominant wavelength |
| Lens | Yellow Diffused |
| Package | 5 mm T-1¾, two through-hole leads |
| Forward voltage | 2.1 V typical, 2.5 V maximum at 20 mA |
| Luminous intensity | 10 mcd minimum, 25 mcd typical at 10 mA |
| Viewing angle | 60° full angle at half intensity, per datasheet |
| Maximum DC forward current | 30 mA at 25 °C; derate with temperature |
| Maximum reverse voltage | 5 V |
| Operating temperature | −40 °C to +85 °C |

## Polarity and wiring

The **anode (A)** is the positive-side lead and the **cathode (K)** is the negative-side lead. Use the cathode indication in Kingbright's package drawing and check the actual device before soldering; lead length alone is unreliable after trimming. Connect a resistor in series with either lead. For a 5 V rail and an intended 10 mA, `(5 V − 2.1 V) / 0.010 A` is about 290 Ω; a **330 Ω** standard resistor gives roughly 9 mA at the typical voltage. Recalculate for the supply, voltage tolerance, and desired brightness.

The LED voltage is a measurement at **20 mA**, not a supply voltage to apply directly. Do not connect the LED across a battery or supply without a current limit. If a GPIO drives it, check the GPIO's current limit and use a driver when needed.

## Mounting notes

Kingbright's drawing gives a roughly 2.54 mm lead spacing. Match the board holes without forcing the leads at the epoxy body. Leave room for the lens and follow the datasheet's lead-bending and solder-temperature precautions. The current limit and brightness data are specified at 25 °C; elevated temperature reduces the permissible forward current.

## Source

- [2010 Kingbright V.10 L-53YD datasheet](https://asset.conrad.com/media10/add/160267/c1/-/en/000184900DS01/tehnicni-podatki-184900-kingbright-ld-20-gb-5mm-difuzna-led-rumena-okrogel-5-mm-20-mcd-60-20-ma-21-v.pdf), package drawing, electrical limits, and optical data.
