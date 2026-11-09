## Overview

Adafruit product 3346 is a Raspberry Pi **I²S stereo amplifier bonnet**, not a standalone speaker. It plugs onto a Pi with a 2×20 GPIO header and drives two external passive speakers. The board has a four-contact JST speaker connector for a compatible enclosed stereo set and separate left/right speaker terminal blocks for other speakers. Speakers and Raspberry Pi are not included.

## Quick reference

| Parameter | Value |
|---|---|
| Audio input | I²S from Pi GPIO18 (bit clock), GPIO19 (word/select clock), GPIO21 (data) |
| Output | Two bridge-tied-load amplifier channels, up to 3 W per channel |
| Speaker loads | 4–8 Ω, one speaker per channel |
| Supply | Through Pi header; 5 V amplifier supply with 3.3 V logic and ground connections |
| Board dimensions | 65.0 × 30.0 × 7.2 mm |
| Connections | Pi 2×20 header; stereo four-contact JST jack; left/right two-terminal speaker outputs |

The pinout lists only the Pi header signals the bonnet uses and its four speaker outputs. It is **not a complete 40-pin GPIO map** or a physical JST contact order. Refer to the board silkscreen and Adafruit pinout guide for connector orientation.

## Header and speaker connections

| Signal | Raspberry Pi physical header position | Function |
|---|---:|---|
| 3V3 | 1 | Logic supply connection |
| 5V | 2 | Amplifier supply connection; Pi header also offers 5 V at pin 4 |
| GND | 6 | Common reference; other Pi ground pins are also present |
| GPIO18 / PCM_CLK | 12 | I²S bit clock |
| GPIO19 / PCM_FS | 35 | I²S left/right word clock |
| GPIO21 / PCM_DOUT | 40 | I²S audio data from Pi to amplifiers |
| L+, L− | Speaker terminal block or JST pair | Left bridge-output channel |
| R+, R− | Speaker terminal block or JST pair | Right bridge-output channel |

The GPIO numbers above are **BCM GPIO numbers**; they are different from physical header positions. Adafruit states that GPIO18, 19, and 21 are fixed for this board. Other GPIO signals remain available through the bonnet's header pads.

## Wiring and power

Connect one 4–8 Ω speaker to each channel's + and − output. Both terminals of each channel are actively driven. Do not connect an output to Pi ground, join the two channels together, or bridge speakers across channels. Adafruit suggests 4 Ω / 3 W or 8 Ω / 1 W speakers; 4 Ω at high volume draws more current. The guide warns that two 3 W loads can draw **over 1.5 A**, so use a 5 V Pi supply with adequate current headroom.

Install and configure the Pi audio software using Adafruit's setup guide before testing playback. The GAIN solder pads default to 6 dB. Cutting the factory jumper selects 9 dB; joining the center and right pads after cutting it selects 3 dB. Check the board revision and pad labels before changing the jumper.

## Sources

- [Adafruit 3346 product page](https://www.adafruit.com/product/3346), board type, load guidance, dimensions, and revision notes.
- [Adafruit Speaker Bonnet pinout guide](https://learn.adafruit.com/adafruit-speaker-bonnet-for-raspberry-pi/pinouts), power, I²S GPIO use, gain pads, and bridge-output wiring.
