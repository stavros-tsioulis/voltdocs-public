## Overview

A **TT motor** is a small brushed DC motor coupled to a plastic reduction gearbox, commonly used to drive robot wheels. This entry covers the **1:48** variant. Adafruit **product 3777** is a documented 1:48 example rated for 3–6 V. TT housings and motor windings from other suppliers can have different speed, current, and mounting details.

## Quick reference

| Property | Value | Scope |
|---|---:|---|
| Gear ratio | 1:48 | This entry's variant |
| Supply | 3–6 V | Adafruit product 3777 |
| No-load speed | 120 rpm at 3 V; 250 rpm at 6 V | Adafruit bench measurements |
| No-load current | 150 mA at 3 V; 160 mA at 6 V | Adafruit bench measurements |
| Stall current | 1.1 A at 3 V; 1.5 A at 6 V | Adafruit bench measurements |
| Body size | 70 × 22 × 18 mm | Adafruit product 3777 |

## Connections and use

The two leads connect to a motor driver output. Reverse polarity to reverse the gearbox output direction. Size the driver and supply for startup and stall current, not only the no-load figure. This motor has no built-in position feedback; add an external encoder if closed-loop wheel speed is required. Keep the wheel load within the gearbox's capability and avoid prolonged stalls.

**FIT0185 is a different DFRobot 12 V metal gearmotor with an encoder and a 131:1 ratio.** Do not substitute its ratings or wiring for a 1:48 TT motor.

## Sources

- [Adafruit 1:48 TT motor, product 3777](https://www.adafruit.com/product/3777), ratings and bench measurements.
- [DFRobot FIT0185 documentation](https://wiki.dfrobot.com/fit0185/), identification of the distinct gearmotor.
