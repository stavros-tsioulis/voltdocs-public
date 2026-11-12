## Overview

The **Murata BLM21BB600SH1D** is a two-terminal **0805 chip ferrite bead**. Murata classifies this BLM21BB variant for **high-speed signal-line EMI suppression** in automotive powertrain and safety equipment. It presents frequency-dependent impedance to unwanted high-frequency current while passing DC through the bead. The suffix **D** denotes paper tape on a 180 mm reel; it does not change the electrical rating.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Impedance | 60 Ω ±25% | 100 MHz |
| Rated current | 800 mA | 125 °C ambient column in Murata's specification |
| Initial DC resistance | 0.13 Ω maximum | Before environmental testing |
| DC resistance after testing | 0.23 Ω maximum | Specified post-test limit |
| Operating temperature | −55 to +125 °C | Manufacturer range |
| Package | 0805 / 2012 metric | Two solder terminals |

## Application guidance

Place the bead **in series** with the signal conductor and keep its return path and routing appropriate for the signal. Its quoted **60 Ω is impedance at 100 MHz**, not 60 Ω of DC resistance and not a fixed 60 Ω over frequency. Check Murata's impedance-versus-frequency data against the noise to be suppressed and verify that insertion loss does not harm the wanted signal. The 0.13 Ω DC resistance limit may still create a material voltage drop in a power rail; Murata lists separate BLM21PG and BLM21SP variants for DC power lines.

The bead is nonpolarized. Observe its current and temperature ratings and verify the final layout and signal integrity. It does not replace overcurrent protection; a ferrite bead can heat or lose effectiveness at high current.

## Source

- [Murata BLM21 SH automotive ferrite-bead reference specification](https://www.murata.com/products/productdata/8796740354078/QNFA9102.pdf), BLM21BB600SH1D row, application classification, temperature limits, and part-number coding.
