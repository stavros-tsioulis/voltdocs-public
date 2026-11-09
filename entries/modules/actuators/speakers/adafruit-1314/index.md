## Overview

Adafruit product 1314 is a bare, 3-inch dynamic speaker for an amplifier that supports a **4 Ω** load. It has two solder terminals and four mounting tabs. It is a passive transducer: it needs an audio power amplifier, not a DC supply or a direct microcontroller pin.

## Quick reference

| Parameter | Value |
|---|---|
| Nominal impedance | 4 Ω ±15% (datasheet measurement at 1 kHz) |
| Rated input | 3 W |
| Maximum input | 5 W per supplied speaker specification; size an amplifier for the 3 W rated input |
| Free-air resonance | 260 Hz ±20% without baffle |
| Effective range | Approximately resonance to 12 kHz at −10 dB |
| Sensitivity | 93.2 dB ±3 dB at 1 W / 1 m |
| Product dimensions | 77.8 × 77.8 × 25.49 mm; approximately 50.5 g |

## Connection and mounting

Connect the amplifier's speaker outputs across the two terminals. The supplied speaker specification identifies the right-hand terminal as positive in its referenced orientation; verify the marked terminal on the physical unit when keeping several speakers in phase. An individual speaker will still play if the pair is reversed, but reversing one speaker in a stereo or multi-speaker system changes its acoustic phase.

Adafruit notes four mounting tabs about 60 mm apart. Use the product's dimension drawing for holes and clearance, and avoid pressing on the cone while mounting. A suitable enclosure or baffle affects bass response; the free-air resonance is not a guaranteed low-frequency response in an enclosure.

## Drive guidance

Select an audio amplifier rated for **4 Ω** and keep sustained output within the 3 W speaker rating. Amplifier supply voltage and the speaker's 3 W audio rating are different quantities. A class-D bridge output has two driven speaker terminals; do not tie either one to ground unless the amplifier documentation explicitly permits it. Turn down volume if the speaker distorts or the voice coil heats.

## Sources

- [Adafruit 1314 product page](https://www.adafruit.com/product/1314), dimensions and product description.
- [Supplied speaker specification](https://cdn-shop.adafruit.com/product-files/1314/C2463-001_datasheet.pdf), impedance, power, resonance, sensitivity, and terminal polarity.
