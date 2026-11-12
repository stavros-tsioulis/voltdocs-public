## Overview

The **XL6001E1** is an XLSEMI constant-current boost LED driver in an **SOP-8L** package. It operates from 3.6–24 V input, uses a nominal 400 kHz oscillator, and regulates the LED-current sense voltage at about 0.22 V. XLSEMI lists a typical **2 A switch-current limit**; the available LED current depends on input voltage, LED-string voltage, and external components.

The [XLSEMI datasheet](https://www.xlsemi.com/datasheet/XL6001-EN.pdf) shows a 12 V input circuit for four to eight series 1 W LEDs, plus a SEPIC example and a PWM dimming circuit. Its 32 V `SW` rating is an **absolute maximum**, so switching spikes and the selected output voltage must stay within the design limits.

## Pinout (SOP-8L, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `EN` | High enables, low disables; floating defaults high. |
| 2 | `VIN` | 3.6–24 V input supply; bypass to ground. |
| 3 | `FB` | LED-current feedback; nominal 0.22 V threshold. |
| 4 | `NC` | No internal connection. |
| 5, 6 | `SW` | Parallel power-switch output pins; join at the switch node. |
| 7, 8 | `GND` | Parallel ground pins; connect both to the ground return. |

## Basic boost connection

Connect the inductor from `VIN` to the joined `SW` pins, and a catch diode from `SW` to the LED/output rail, as in XLSEMI's application circuit. Place input and output capacitors close to the current loop. The sense resistor returns from the LED string to ground, with its upper node connected to `FB`; nominally `ILED ≈ 0.22 V / RS`. A 0.63 Ω resistor, for example, sets roughly 350 mA.

XLSEMI reports **92% efficiency** for 12 V input driving six 1 W LEDs at 0.3 A. It provides the component values and layout guidance for the supported circuits. Do not use the 2 A switch limit as a guaranteed LED-output current or treat the 32 V absolute switch rating as a recommended output setting.
