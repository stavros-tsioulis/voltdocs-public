## Overview

The Holtek **HT16K33** combines an I²C-controlled LED matrix driver, display RAM, key scanning, and 16-step global dimming. The package matters: the **28-pin SOP-A** exposes 16 row and 8 common outputs for up to 128 LEDs, while the **24-pin SOP-A** exposes 12 row and 8 common outputs for up to 96 LEDs. The pin numbers and address-selection lines differ. This entry includes a separate pinout for each package.

## Quick reference

| Parameter | 28-pin SOP-A | 24-pin SOP-A |
|---|---:|---:|
| Supply | 4.5–5.5 V | 4.5–5.5 V |
| Matrix outputs | 16 ROW × 8 COM | 12 ROW × 8 COM |
| Key-scan capacity | 13 × 3 | 10 × 3 |
| Address inputs | A2, A1, A0 | A1, A0 |
| I²C addresses | 0x70–0x77 | 0x70–0x73 |
| Dimming | 16 levels | 16 levels |
| I²C clock | Up to 400 kHz | Up to 400 kHz |

The datasheet specifies SDA and SCL input-high voltage as at least **0.7 × VDD**. At a 5 V supply that is 3.5 V, so 3.3 V pull-ups are not guaranteed to register as high. Use a suitable level shifter or otherwise meet the input thresholds.

## Pin functions

- **VDD/VSS:** Positive supply and ground. Bypass close to the IC.
- **SDA/SCL:** I²C data and clock. SDA is bidirectional; SCL is an input. Use bus pull-ups to a suitable voltage.
- **COM0/AD:** Active-low display common output and address-source signal during reset/key scan.
- **COM1/KS0–COM3/KS2:** Active-low display common outputs; active-high key-scan source outputs during scanning.
- **COM4–COM7:** Remaining active-low display common outputs.
- **ROW pins:** Active-high LED row outputs. Multiplexed pins also serve as address inputs, key-scan inputs, or the configurable interrupt output. See the package-specific JSON pinouts for physical pin numbers.

For the **28-pin** package, pin 1 is VSS, pins 2–9 are COM0–COM7, pins 10–25 are the ROW15–ROW0 group, pin 26 is SCL, pin 27 is SDA, and pin 28 is VDD. For the **24-pin** package, pin 1 is VSS, pins 2–9 are COM0–COM7, pins 10–21 are ROW11–ROW0, pin 22 is SCL, pin 23 is SDA, and pin 24 is VDD. The row signals within each group are numbered in descending order around the package; use the pinout diagram for each exact position.

## Basic use

Connect the LED anodes to ROW outputs and cathodes to COM outputs as shown in the datasheet's matrix circuit. The internal scan logic multiplexes the COM lines; size the matrix and brightness with the datasheet's row and common drive-current limits in mind. Connect key switches only to the specified KS/K multiplexed pins and configure the address inputs for the intended I²C address.

After power-up, enable the oscillator with system setup command **0x21**, then turn on the display with **0x81** before writing display RAM. Adafruit-style backpacks add their own header and address jumpers; check the particular backpack schematic before treating its header as an IC pinout.

## Sources

- [Holtek HT16K33 datasheet, Rev. 1.10](https://cdn-shop.adafruit.com/datasheets/ht16K33v110.pdf), manufacturer-authored copy; package pin assignments and electrical thresholds are on printed pages 3–6.
