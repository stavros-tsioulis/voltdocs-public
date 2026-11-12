## Overview

The **TPS7A4700** is a Texas Instruments 1 A low-noise positive LDO in a 5 × 5 mm VQFN-20 package. The recommended input range in the current datasheet is **3–35 V**. Its ANY-OUT pins set an output from **1.4–20.5 V in 100 mV steps** without external feedback resistors. The related TPS7A4701 can also use an external feedback divider for an adjustable output up to 34 V.

TI specifies 4.17 µV RMS output noise over 10 Hz–100 kHz at 1.4 V output with 1 µF on `NR` and 50 µF at the output. The typical dropout is 307 mV at 1 A. Noise, ripple rejection, and available current depend on the stated test conditions and thermal design. See the [TI TPS7A470x datasheet](https://www.ti.com/lit/ds/symlink/tps7a47.pdf) for those conditions.

## Pinout (RGW VQFN-20, top view)

| Pin | Signal | Function |
|---|---|---|
| 1, 20 | `OUT` | Regulated output; join both pins and bypass to ground. |
| 2, 17–19 | `NC` | No internal connection; may be left open. |
| 3 | `SENSE` | Must connect to `OUT`, preferably at the load. On TPS7A4701 this is `SENSE/FB`. |
| 4, 5 | `6P4V2`, `6P4V1` | Each grounded pin adds 6.4 V to the output setting. |
| 6 | `3P2V` | Ground to add 3.2 V. |
| 7 | `GND` | Ground reference. |
| 8 | `1P6V` | Ground to add 1.6 V. |
| 9 | `0P8V` | Ground to add 0.8 V. |
| 10 | `0P4V` | Ground to add 0.4 V. |
| 11 | `0P2V` | Ground to add 0.2 V. |
| 12 | `0P1V` | Ground to add 0.1 V. |
| 13 | `EN` | Enable input; connect to `IN` if always enabled. |
| 14 | `NR` | Noise-reduction capacitor to ground. |
| 15, 16 | `IN` | Supply input; join both pins and bypass to ground. |
| Exposed pad | `GND` | Internally grounded; solder to a large ground plane. |

## Programming and connection

Leave a programming pin open to exclude its increment, or connect it to ground to add its labeled voltage to the 1.4 V base. **Do not drive these pins to any other voltage.** For example, 3.3 V uses `1P6V`, `0P2V`, and `0P1V` tied to ground. For 5.0 V, ground `3P2V` and `0P4V`. There is no 50 mV increment on this device.

Connect `SENSE` to `OUT`; leaving it open breaks the regulation loop. TI requires at least 1 µF from `IN` to ground, at least 10 µF from `OUT` to ground, and at least 10 nF from `NR` to ground for stability. TI recommends 10 µF input, 47 µF output, and 1 µF noise-reduction capacitors for the best AC performance. Place them close to the pins and use the thermal pad to conduct heat into a ground plane.

As with any linear regulator, dissipated power is approximately `(VIN − VOUT) × IOUT`. Check the resulting junction temperature before choosing a high input voltage and load current.
