## Overview

The Newstar **HD107S-5050** integrates red, green, and blue LEDs with a clocked serial controller in a six-pad surface-mount package. Unlike a bare LED, its pads carry power, ground, data, and clock. The datasheet specifies 8-bit control for each color, a 5-bit global brightness setting, and a PWM rate above 26 kHz. Newstar describes it as compatible with APA102-style control.

## Quick reference

| Parameter | Value |
|---|---|
| Supply | 5 V nominal; electrical-characteristics table uses 4.5–5.5 V |
| Package | 5050-class surface mount, six pads |
| Control | Separate clock and data inputs and outputs |
| Color resolution | 8 bits per RGB channel |
| Global brightness | 5 bits, 32 settings |
| PWM frequency | Above 26 kHz, per datasheet |
| Listed maximum transfer speed | 30 MHz |
| LED output-current limit in electrical table | 20 mA per color |

The datasheet contains inconsistent absolute-maximum supply and temperature tables. Use the 4.5–5.5 V electrical-characteristics range for design, and check the exact production revision before relying on a limit outside that range.

## Pin connections

| Pad | Symbol | Function |
|---|---|---|
| 1 | SDI | Serial data input from the controller or preceding pixel |
| 2 | CKI | Serial clock input |
| 3 | GND | Signal and supply return |
| 4 | VCC | Positive supply |
| 5 | CKO | Clock output to the next pixel |
| 6 | SDO | Data output to the next pixel |

The datasheet's application drawing places SDI, CKI, and GND on one side and SDO, CKO, and VCC on the other. Follow its mechanical drawing and orientation mark when making a footprint; the table above gives electrical pad numbers and must not be interpreted as a top-view footprint by itself.

## Using a chain

Connect SDO and CKO of each pixel to SDI and CKI of the next. Distribute 5 V and ground to every pixel, with local bypass capacitors and power injection where the supply drop or total current warrants it. The controller must share ground with the chain. Budget the supply for the expected color settings and pixel count. The input voltage must remain within the device's supply rails; use a suitable logic interface when a lower-voltage controller cannot meet the input levels.

Use an APA102-compatible driver as the starting protocol choice and verify the actual frame format on the selected Newstar revision. Do not connect this part using a single-wire WS2812-style data stream.

## Source

- [Newstar HD107S-5050 specification, Rev. 01](https://www.hd107s-led.com/wp-content/uploads/sites/48/2020/04/HD107S-RGB-LED-5050.pdf), pin table, application drawing, and electrical characteristics.
- [Newstar product page](https://www.newstarleds.com/HD107S-NS107S-LED-Chip-with-clock-wire-high-fresh-rate-p6303703.html).
