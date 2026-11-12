## Overview

The Worldsemi **WS2815B-V1** is a 12 V addressable RGB LED in a six-pad 5050-class package. It has a primary data input, a second data input for the backup path, and one data output. The higher supply voltage helps reduce distribution current and voltage drop in long installations. This entry applies to **WS2815B-V1**; other WS2815 family members have different current ratings.

## Quick reference

| Parameter | Value |
|---|---|
| Supply | 12 V nominal; datasheet lists 9.5–13.5 V as its supply rating |
| Package | Six-pad 5050 surface mount |
| Data format | 24 bits per pixel, GRB order, most significant bit first |
| Data rate | 800 kb/s stated |
| Reset interval | Low for more than 280 µs |
| Input-high level | At least 2.7 V in electrical table at 12 V supply |
| Input-low level | At most 1.5 V in electrical table at 12 V supply |
| Operating temperature | −40 °C to +65 °C |

The 9.5–13.5 V figure appears under **absolute maximum ratings** in this datasheet; use a regulated 12 V supply and do not treat the endpoints as a recommended operating range. Worldsemi lists the B-series as a 12 mA channel-current variant.

## Pin connections

| Pad | Symbol | Function |
|---|---|---|
| 1 | NC | No internal connection; leave unconnected |
| 2 | VDD | +12 V pixel supply |
| 3 | DO | Data output to the next pixel |
| 4 | DIN1 | Primary data input |
| 5 | GND | Supply and signal return |
| 6 | DIN2 | Secondary data input |

The datasheet's top-view pin diagram places pads 4–6 on the left and 3–1 on the right. The NC pad is **not** a second data output. Verify the corner marker and exact package revision before making a footprint.

## Using a chain

Drive the first pixel's DIN1 with a WS2815-compatible 800 kb/s GRB data stream. Route the secondary data path according to the selected strip or board design and the Worldsemi reference circuit; do not treat DIN2 as a clock. Share ground between the controller and 12 V supply. The data input is a low-voltage logic signal with a specified 2.7 V high threshold at 12 V supply; never apply 12 V to DIN1 or DIN2. Size power wiring and injection points for the number of pixels and chosen brightness.

Each pixel consumes its own 24 bits and passes the rest through DO. Hold the line low for more than 280 µs to latch a complete frame.

## Sources

- [Worldsemi WS2815B-V1 datasheet, V2.2](https://www.world-semi.com/web/userfiles/productfile/WS2815B_V1_V2.2_EN.pdf).
- [Worldsemi WS2815 family listing](https://www.world-semi.com/web/index.php?classid=306&id=0&lanstr=en&topclassid=16).
