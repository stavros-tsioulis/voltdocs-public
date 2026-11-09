# KY-006 passive piezo buzzer module

## Overview

The Joy-IT SensorKit KY-006 is a small **passive** piezo sound module. It has no oscillator for a fixed beep: the controller supplies a square wave, and that frequency sets the pitch. Joy-IT lists a 3.3–5 V operating range and a 1.5–2.5 kHz tone-generation range for its board. Other boards sold as KY-006 can differ electrically, especially at the middle header pin; check the labels and seller documentation for a clone.

## Quick reference

| Parameter | Joy-IT KY-006 |
|---|---|
| Drive | Square wave or PWM on Signal |
| Operating voltage | 3.3–5 V |
| Stated tone range | 1.5–2.5 kHz |
| Board size | 18.5 × 15 mm |
| Header | Three positions: Signal, +V, GND |

## Header and wiring

Joy-IT's pin assignment names the three positions GND, +V, and Signal. On the documented board, the header is marked `S`, `+`, and `−`; match those marks when wiring because the view from the front and back reverses the apparent order.

| Mark | Function | Typical connection |
|---|---|---|
| S | Waveform input | Controller PWM/tone output |
| + | Optional positive supply on the Joy-IT board | 3.3 V or 5 V when required by the controller setup |
| − | Ground/return | Controller ground |

Joy-IT's Arduino example uses only S and GND, while its Raspberry Pi instructions also connect +V to 3.3 V to avoid relying on the signal pin for all supply current. Follow the setup that matches the board and controller. Do not assume the middle pin of an unbranded KY-006 clone is connected; some variants leave it open.

```text
controller tone output ── S
controller ground ──────── −
optional 3.3–5 V ──────── +   (when required for this board/setup)
```

An approximately 2 kHz square wave is a sensible starting point. Stop the waveform to stop the tone. A steady high level does not generate a sustained pitch. Confirm the controller pin's current rating before direct drive.

## Source

- [Joy-IT SensorKit KY-006 guide and pin assignment](https://sensorkit.joy-it.net/en/sensors/ky-006)
