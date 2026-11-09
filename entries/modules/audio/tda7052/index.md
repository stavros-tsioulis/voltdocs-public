# TDA7052 — 1 W mono BTL audio amplifier

## Overview

The TDA7052 is a fixed-gain mono audio amplifier for battery-powered equipment. Its two outputs drive opposite sides of a speaker, so the speaker connects **between OUT1 and OUT2**, without an output coupling capacitor. The original Philips datasheet specifies an 8-lead DIP package for this part. TDA7052A and TDA7052B are different devices with DC volume control; check their own pinouts before substitution.

## Quick reference

| Parameter | Value |
|---|---|
| Supply voltage | 3–18 V |
| Quiescent current | 4 mA typical, no load |
| Voltage gain | 39 dB typical |
| Output power | 1.2 W typical into 8 Ω at 6 V and 10% THD |
| Speaker connection | Between pins 5 and 8; neither lead goes to ground |
| Package | 8-lead DIP (SOT97-1) in the cited datasheet |

The 1.2 W figure is measured at **10% distortion**. It is not a low-distortion output-power guarantee.

## DIP-8 pinout

```text
           ┌───────────┐
   VP    1 │           │ 8  OUT2
   IN    2 │  TDA7052  │ 7  NC
   GND1  3 │           │ 6  GND2
   NC    4 │           │ 5  OUT1
           └───────────┘
```

| Pin | Signal | Function |
|---|---|---|
| 1 | VP | Positive supply |
| 2 | IN | Audio signal input |
| 3 | GND1 | Signal ground |
| 4 | NC | No internal connection |
| 5 | OUT1 | First bridge output; one speaker lead |
| 6 | GND2 | Substrate/power ground |
| 7 | NC | No internal connection |
| 8 | OUT2 | Second bridge output; other speaker lead |

## Basic connection

```text
audio source ───────────── pin 2 IN       pin 5 OUT1 ──┐
signal ground ──────────── pin 3 GND1                  8 Ω speaker
power ground ───────────── pin 6 GND2   pin 8 OUT2 ──┘
+6 V supply ────────────── pin 1 VP
```

Place supply decoupling close to VP and ground. The datasheet's application circuit shows 100 nF and 220 µF supply capacitors for its 6 V, 8 Ω example. Pins 4 and 7 are unconnected. Keep both speaker leads isolated from ground; grounding either bridge output can overload the amplifier.

## Source

- [Philips/NXP TDA7052 product specification, pinning and application circuit](https://www.nxp.com/docs/en/data-sheet/TDA7052.pdf)
