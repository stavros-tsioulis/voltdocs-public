## Overview

**EC11** is used broadly for 11 mm contacting rotary encoders. Alps Alpine's EC11E series is a documented example with two incremental output phases, A and B, relative to a common contact. Some part numbers add a shaft push switch, while shaft length, detent count, and pulses per revolution vary. The family name alone is insufficient for a single five-terminal PCB footprint.

## Quick reference

| Contact/function | Use |
|---|---|
| A | First encoder phase |
| C | Encoder common |
| B | Second encoder phase, offset from A |
| D and E, if fitted | Separate shaft push-switch contacts |

Alps Alpine's EC11E variants include 9, 15, or 18 pulses and several detent options. The cited series is rated at 10 mA, 5 V DC.

## Design and wiring

Bias A and B with pull-up or pull-down resistors and decode their phase sequence to determine direction. Contact bounce is expected; use filtering or a decoder that handles invalid transitions. Debounce the optional push switch independently. This is an incremental encoder, not a potentiometer or an absolute position sensor.

Use the complete manufacturer part number and drawing for A/C/B pad order, optional D/E contacts, mounting tabs, shaft style, and actuator height. Other EC11-style products may have similar appearance and different PCB patterns.

## Sources

- [Alps Alpine EC11 metal-shaft encoder catalog](https://tech.alpsalpine.com/assets/catalog/product-catalog-ec-all.en.pdf), A/C/B and optional D/E contact drawings.
- [Alps Alpine EC11 series overview](https://tech.alpsalpine.com/e/products/category/encorders/sub/01/), output, variants, and rating.
