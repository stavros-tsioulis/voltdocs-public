# TDA7297 — dual bridge audio amplifier

## Overview

The STMicroelectronics TDA7297 is a two-channel audio power amplifier in a 15-lead Multiwatt package. Each channel uses a bridge-tied output pair, so each speaker connects **between its two output pins**. The device has separate signal and power grounds, plus standby and mute controls. ST's application circuit uses no output coupling capacitors.

## Quick reference

| Parameter | Value |
|---|---|
| Supply range | 6–18 V in the product overview; 6.5–18 V in the electrical-characteristics table |
| Typical output power | 15 W per channel at 16.5 V, 8 Ω, 10% THD |
| Typical voltage gain | 32 dB |
| Typical quiescent current | 50 mA, no load |
| Package | Multiwatt 15 |

The 15 W rating is measured at **10% distortion** and the stated supply and load. It should not be treated as clean output power at 12 V.

## Pinout

Read pin numbers from ST's **top-view package drawing** before laying out a board; a front-face view can reverse the apparent order.

| Pin | Signal | Function |
|---|---|---|
| 1 | OUT1+ | Channel 1 bridge output, speaker lead A |
| 2 | OUT1− | Channel 1 bridge output, speaker lead B |
| 3 | VCC | Positive supply |
| 4 | IN1 | Channel 1 audio input |
| 5 | NC | No internal connection |
| 6 | MUTE | Mute control input |
| 7 | ST-BY | Standby control input |
| 8 | PW-GND | Power ground |
| 9 | S-GND | Signal ground |
| 10 | NC | No internal connection |
| 11 | NC | No internal connection |
| 12 | IN2 | Channel 2 audio input |
| 13 | VCC | Positive supply |
| 14 | OUT2− | Channel 2 bridge output, speaker lead B |
| 15 | OUT2+ | Channel 2 bridge output, speaker lead A |

## Connection and startup

Connect both VCC pins to the supply and decouple it close to the amplifier; ST shows 470 µF and 100 nF in its example circuit. Connect IN1 and IN2 through 0.22 µF coupling capacitors. Connect one speaker between pins 1 and 2 and the other between pins 15 and 14. Bring signal and power grounds to the appropriate return paths. Pins 5, 10, and 11 are unconnected; there is **no SVR capacitor pin** on this part.

To avoid a turn-on pop with processor control, raise ST-BY first while MUTE stays low, allow the input capacitors to charge, then raise MUTE. ST suggests 100–200 ms between those actions. In a simple supply-controlled circuit, ST shows a resistor/capacitor network tying the two controls together; follow that schematic for component values.

Neither speaker's “negative” lead is ground. Do not connect a bridge output to ground or tie the two channels' speaker returns together. Size the heatsink for the actual supply voltage, load, output level, and ambient temperature.

## Source

- [STMicroelectronics TDA7297 datasheet: package pinning and application circuits](https://www.st.com/resource/en/datasheet/tda7297.pdf)
