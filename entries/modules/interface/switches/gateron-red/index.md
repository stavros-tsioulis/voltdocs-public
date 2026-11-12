## Overview

**Gateron Red** describes several linear mechanical keyswitch variants. This entry uses the manufacturer's **G Pro 3.0 Red** as a documented example. It is a momentary, normally-open contact that closes when the key is pressed. Its two metal switch pins are electrically interchangeable; any extra plastic locating posts on a 5-pin mechanical variant are not electrical terminals.

## Quick reference

| Parameter | G Pro 3.0 Red example |
|---|---|
| Feel | Linear |
| Operating force | 45 ± 15 gf |
| Pre-travel | 2.0 ± 0.6 mm |
| Total travel | 4.0 mm maximum |
| Contact action | Momentary closure between two metal pins |

## Design and wiring

Place the two electrical contacts in the keyboard matrix or input circuit and debounce the resulting signal. A keyboard matrix may need a series diode per key for the chosen rollover behavior; the switch itself contains no diode. Check whether the selected switch has a plate-mount 3-pin or PCB-mount 5-pin mechanical pattern before choosing a socket or footprint.

“Red” indicates a broad switch style, not a guaranteed force or footprint across every Gateron family. Use the complete ordered variant's drawing for dimensions, LED compatibility, and contact rating.

## Sources

- [Gateron G Pro 3.0 switch specifications](https://www.gateron.com/products/gateron-g-pro-30-switch-set?VariantsId=10621), Red force, travel, and mount options.
