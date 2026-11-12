## Overview

The Newstar **APA107** integrates red, green, and blue emitters with a clocked serial controller in a 5050-class package. Its six surface-mount pads carry power, ground, data input/output, and clock input/output. The datasheet describes 8-bit color control and 5-bit global brightness. It is a clocked addressable pixel, not a bare two-terminal LED.

## Quick reference

| Parameter | Value |
|---|---|
| Supply | 5 V nominal; electrical table lists 5.0 V typical and 5.5 V maximum |
| Package | 5050-class surface mount, six pads |
| Control | Separate serial data and clock lines |
| Color resolution | 8 bits per RGB channel |
| Global brightness | 5 bits (32 settings) |
| Input-high threshold | At least 0.7 × VDD per electrical table |
| Maximum supply stress rating | 6.0 V; not an operating target |
| Operating temperature | −40 °C to +70 °C in the datasheet |

Newstar's product information describes an APA102-compatible control protocol and approximately 9 kHz PWM for this part. Confirm the controller profile and production variant if timing or camera behavior matters.

## Pin connections

| Pad | Symbol | Function |
|---|---|---|
| 1 | SDI | Data input |
| 2 | CKI | Clock input |
| 3 | GND | Signal and power return |
| 4 | VCC | Positive supply |
| 5 | CKO | Clock output to the next pixel |
| 6 | SDO | Data output to the next pixel |

The datasheet's application drawing places the three inputs/ground on one side and the outputs/supply on the other. Use the package drawing to orient the footprint.

## Using a chain

Connect each pixel's SDO and CKO to the next pixel's SDI and CKI. Run 5 V and ground to every pixel; add local supply bypassing and power injection as total current and trace voltage drop require. Share ground with the controller. At a 5 V supply, the stated 0.7 × VDD high-level threshold is 3.5 V, so a 3.3 V GPIO is not guaranteed to meet it; use a suitable level shifter if needed. Budget supply current for simultaneous bright RGB output.

Use a clocked APA102-compatible driver as the starting point. A one-wire WS2812 signal does not provide the required clock.

## Sources

- [Newstar APA107 specification, Rev. 01](https://datasheet4u.com/pdf/1273359/APA107.pdf), manufacturer-authored copy with pin and electrical tables.
- [Newstar APA107 protocol overview](https://newstar-ledstrip.com/3g/newsview.asp?id=193).
