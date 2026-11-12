## Overview

The **Bourns MF-USMF050-2** is a **1210 surface-mount polymer PTC resettable overcurrent protector**. Under an excessive current it heats, its resistance rises sharply, and it limits current until the fault and power are removed and it cools. The two pads are nonpolarized. It is useful in low-voltage power paths, including suitable USB designs, but its ratings and thermal behavior must be checked for the actual circuit.

## Quick reference

| Parameter | Value |
|---|---|
| Hold current at 23 °C | 0.50 A |
| Trip current at 23 °C | 1.00 A |
| Maximum voltage | 13.2 V |
| Maximum fault current | 40 A |
| Minimum initial resistance | 0.18 Ω at 23 °C |
| Maximum post-trip resistance | 0.90 Ω one hour after trip |
| Maximum time to trip | 0.10 s at 8 A and 23 °C |
| Typical tripped power dissipation | 0.6 W at 23 °C |
| Package | 1210 (about 3.43 × 2.8 mm maximum footprint) |

## Behavior and design use

Place the device **in series** with the supply path. Account for the voltage drop and heating from its initial resistance in normal operation; the resistance can rise after a trip. The 0.5 A hold and 1 A trip values are specified at **23 °C**, so inspect Bourns's temperature-derating curve when the board runs hotter. The 0.10 s trip figure applies at **8 A**, not at every overload current.

A PTC does **not** open like a one-time fuse. It continues to pass limited current while tripped and may re-enable the load after cooling. Check that this behavior is safe for the protected circuit and that available fault current and operating voltage stay within the part's limits. The datasheet provides pad layout and soldering guidance for the 1210 footprint; do not substitute a similarly sized part solely on footprint.

## Sources

- [Bourns MF-USMF series datasheet](https://www.bourns.com/docs/product-datasheets/mf-usmf.pdf), MF-USMF050 electrical row, package, and thermal data.
- [Bourns MF-USMF050-2 listing at DigiKey](https://www.digikey.com/en/products/detail/bourns-inc/MF-USMF050-2/1014926), specific orderable suffix identification.
