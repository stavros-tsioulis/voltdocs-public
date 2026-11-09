## Overview

Adafruit product 1890 is a lightweight, 28 mm metal-frame dynamic speaker with attached wires. It is intended for small audio projects and an amplifier that can drive an **8 Ω** load. It is not an amplifier or an active buzzer.

## Quick reference

| Parameter | Value |
|---|---|
| Nominal impedance | 8 Ω ±20% at 1 kHz |
| Continuous rated input | 0.25 W |
| Short-term maximum input | 0.5 W (datasheet one-minute test); not a continuous operating target |
| Free-air resonance | 680 Hz ±20% at 1 V |
| Frequency range | Approximately resonance to 10 kHz |
| Sound pressure level | 93 dB ±3 dB, measured at 0.1 W / 0.1 m |
| Size and mass | 28 mm diameter, 4.5 mm height, about 6 g |

## Wiring

Connect the two speaker wires to an amplifier's speaker output pair. The supplied speaker datasheet specifies a terminal marked **+** for acoustic polarity: a positive current into that terminal moves the diaphragm forward. Follow the marking or the actual wire identification on the supplied unit; color alone is not a substitute for checking the product. Keep the same polarity across multiple speakers.

The speaker is a low-impedance audio load. Do not connect it directly to a microcontroller output. On a bridge-output class-D amplifier, neither speaker lead is necessarily ground; connect both to the amplifier's designated outputs.

## Power and mechanical notes

The 0.5 W figure is a short-term limit. Use the **0.25 W continuous rating** for sustained audio and start at low volume, especially with amplifiers capable of more power. Adafruit specifically cautions that a 1.7 W class-D breakout can damage it when driven hard. Mount it by the frame and keep the diaphragm unobstructed.

## Sources

- [Adafruit 1890 product page](https://www.adafruit.com/product/1890), dimensions, ratings, and amplifier caution.
- [Supplied speaker datasheet](https://cdn-shop.adafruit.com/datasheets/1890_8ohmMetalSpeaks.pdf), continuous and short-term power, impedance, resonance, and polarity definition.
