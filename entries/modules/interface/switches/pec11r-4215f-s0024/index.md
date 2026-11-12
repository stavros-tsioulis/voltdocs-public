## Overview

The **Bourns PEC11R-4215F-S0024** is a 12 mm contacting incremental rotary encoder with a push switch. Turning the shaft produces two offset contact sequences on A and B relative to common C; pressing the shaft closes a separate momentary SPST switch. This is not a potentiometer and does not provide an absolute angle.

## Quick reference

| Contact | Function |
|---|---|
| A | First quadrature phase |
| C | Common encoder contact |
| B | Second quadrature phase |
| SW1, SW2 | Normally-open push-switch pair |

The ordered S0024 variant has a push switch and a 24-pulse code in the Bourns ordering system. Use the product's terminal view to place A–C–B and the two switch pads; mounting tabs are mechanical and not signal contacts.

## Design and wiring

Use pull-up or pull-down bias on A and B, and decode their phase order to infer rotation direction. Contact bounce occurs, so debounce or use an encoder-decoding algorithm that tolerates transitions. The push switch also needs input bias and debounce. The datasheet rates the contacting output and push switch at **10 mA, 5 V DC** for resistive loads; use them as logic contacts, not power switches.

Check shaft style, length, detent count, pulse count, and mounting dimensions against the complete part number. Bourns specifies a 60 rpm maximum operating speed and 30,000 rotation cycles minimum for the series.

## Sources

- [Bourns PEC11R series datasheet](https://www.bourns.com/docs/Product-Datasheets/pec11R.pdf), terminal labels, code options, and ratings.
