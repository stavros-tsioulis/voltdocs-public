## Overview

The Kingbright **L-53SRC-J4** is a water-clear, super-bright red indicator LED in a **5 mm** T-1¾ through-hole body. The source draft described a 3 mm `L-53SRC-J3`; the part-specific Kingbright datasheet and distributor listings identify the documented J4 part as 5 mm. A narrow 20° beam gives high on-axis intensity.

## Quick reference

| Parameter | Value |
|---|---|
| Dominant wavelength | 640 nm typical at 20 mA |
| Luminous intensity | 3300 mcd minimum, 5000 mcd typical at 20 mA |
| Forward voltage | 2.1 V typical, 2.5 V maximum at 20 mA |
| Maximum DC forward current | 30 mA at 25 °C |
| Maximum reverse voltage | 5 V |
| Operating temperature | −40 °C to +85 °C |
| Nominal lead spacing | 2.54 mm |

## Polarity and wiring

The cathode is marked in Kingbright's package drawing; the other lead is the anode. Connect the anode toward the positive supply through a current-limiting resistor and the cathode toward the return. Do not rely only on lead length after trimming.

For a 5 V rail and a 10 mA design target, the typical 2.1 V forward voltage gives `(5 V − 2.1 V) / 0.010 A = 290 Ω`; a 330 Ω standard value gives about 9 mA at that typical voltage. Recalculate for the supply and forward-voltage spread. The 30 mA rating is an absolute maximum at 25 °C and must be derated at higher ambient temperatures. Check the drive pin's rating if powered directly from a GPIO.

## Mounting and handling

Match the 5 mm package and 2.54 mm lead spacing in the mechanical drawing. Kingbright warns about electrostatic discharge and power surges, and specifies lead soldering limits. Avoid bending the leads at the epoxy body.

## Source

- [Kingbright L-53SRC-J4 datasheet, V.4A](https://static.rapidonline.com/pdf/55-9213_v1.pdf), manufacturer-authored copy.
