# KY-012 active piezo buzzer module

## Overview

The Joy-IT SensorKit KY-012 contains an **active** piezo buzzer. Applying DC voltage between its signal (`S`) and ground (`−`) positions makes a fixed tone near 2.5 kHz; the controller does not need to generate that carrier frequency. This description is for the Joy-IT board. Other modules sold as KY-012 can wire the middle position differently, so check the marks and documentation on the actual board.

## Quick reference

| Parameter | Joy-IT SensorKit KY-012 |
|---|---|
| Operating drive | 3.3–5 V between S and GND |
| Maximum current | 30 mA |
| Tone frequency | 2.5 kHz ± 300 Hz |
| Minimum sound output | 85 dB; measurement distance is not stated on the guide |
| Operating temperature | −20 to +70 °C |
| Listed module size | 19 × 15.5 × 11 mm |

## Header and wiring

The Joy-IT manual shows three positions labeled `S`, `+`, and `−`. Its Arduino and Raspberry Pi examples wire **S and − only**, leaving the middle `+` position open. The manual describes the active buzzer as sounding when 3–5 V is applied between S and ground. Do not assume that the middle position must be powered on this board. If using a different KY-012 clone, verify the internal connections before applying power.

```text
controller digital output ── S
controller ground ──────── −
middle + position ──────── open in the Joy-IT examples
```

Set S high to sound the buzzer and low to silence it. The 30 mA maximum current may exceed a microcontroller's safe output current; check the specific pin rating, or use a transistor driver. If using an external supply through a driver, share the required ground reference with the controller. A PWM pattern can switch the sound on and off, but cannot tune the internal oscillator like a passive KY-006.

## Sources

- [Joy-IT SensorKit KY-012 guide and specifications](https://www.sensorkit.joy-it.net/en/sensors/ky-012)
- [Joy-IT KY-012 manual, S-to-ground wiring examples](https://joy-it.net/files/files/Produkte/COM-KY012APB/COM-KY012APB_Manual_2024-05-06.pdf)
