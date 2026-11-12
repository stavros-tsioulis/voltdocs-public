## Overview

The Worldsemi **WS2813B-V5/W** is a 5050-class RGB pixel with an integrated controller. It accepts a one-wire, 24-bit color stream and has a second signal path for continuity across a failed pixel in a correctly wired chain. This entry describes the **V5/W package**; other WS2813 variants and the newer V6 series can have different electrical or pin details.

## Quick reference

| Parameter | Value |
|---|---|
| Supply range in V5/W datasheet | 3.7–5.3 V; 5 V nominal |
| Package | Six-pad 5050 surface mount |
| Data format | 24 bits per pixel, GRB order, most significant bit first |
| Data rate | Up to 800 kb/s |
| Reset interval | Low for more than 280 µs |
| PWM refresh | 2 kHz stated |
| RGB channel current | 16 mA per channel stated in Worldsemi family listing |
| Input-high threshold | At least 0.7 × VDD in V5/W electrical table |

## Pin connections

| Pad | Symbol | Function |
|---|---|---|
| 1 | BO | Backup data output |
| 2 | VCC | Pixel supply |
| 3 | DO | Primary data output |
| 4 | DIN | Primary data input |
| 5 | GND | Supply and signal return |
| 6 | BIN | Backup data input |

The pin diagram is a **top view** with pads 4–6 on the left and 3–1 on the right. Check the corner marker and the exact part revision before laying out the footprint.

## Using a chain

Follow the datasheet's typical circuit: connect each **DO** to the next **DIN** and each **BO** to the next **BIN**. Its drawing ties the first pixel's BIN to ground. Keep the controller ground common with the LED supply. Distribute 5 V and ground to each pixel and size copper and power injection for the expected simultaneous RGB load.

The controller sends 24-bit **G, R, B** data, high bit first. Each pixel consumes its own 24 bits and forwards the remainder. Hold data low for more than 280 µs to latch a frame. A 3.3 V output is below the specified 3.5 V input-high threshold when VDD is 5 V; use level shifting unless the actual part revision specifies a lower threshold. Worldsemi's 2026 V6 upgrade notice changes that threshold, so do not assume interchangeability.

## Sources

- [Worldsemi WS2813B-V5/W datasheet, V6.0](https://www.world-semi.com/web/userfiles/productfile/WS2813B-V5WDatasheet_V6.0_EN.pdf).
- [Worldsemi WS2813 family listing](https://www.world-semi.com/ws2813-family/).
- [Worldsemi WS2813B V6 upgrade notice](https://www.world-semi.com/web/index.php?classid=19&id=591&lanstr=en&topclassid=19).
