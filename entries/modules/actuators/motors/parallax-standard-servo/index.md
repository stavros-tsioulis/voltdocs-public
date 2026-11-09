## Overview

The **Parallax Standard Servo, 900-00005** is a position servo for robotics and educational projects. It turns to and holds an approximately 0–180° position commanded by a servo pulse. The current product is the **digital revision** released in 2022; Parallax provides separate documentation for the earlier analog revision. This page's figures describe the current product. The Parallax Continuous Rotation Servo is a different device with a different control behavior.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Supply voltage | 4–6 V DC | Current product |
| Torque | 38 oz-in | At 6 V |
| Speed per 60° | 0.23 s / 0.19 s | At 4.8 V / 6 V |
| No-load moving current | 100 mA | At 6 V |
| Resting current | 20 mA | Manufacturer figure |
| Control pulse rate | 50 Hz | Servo position signal |
| Weight | 42 g | Servo body |

The output uses a 25-tooth 3F spline and POM resin gears. Parallax lists an approximate body size of 55.8 × 19 × 40.6 mm excluding the horn.

## Cable connections

```pinout
ic
```

| Wire | Connection | Purpose |
|---|---|---|
| Black | `GND` | Servo supply return; connect to controller ground |
| Red | `V+` | Regulated 4–6 V supply |
| White | `SIGNAL` | 50 Hz position-control pulse |

The diagram identifies the functions by wire color. Check the connector orientation against the board's ground, power and signal markings before inserting it.

## Position control

For the current digital revision, Parallax states an operational pulse range of **500–2530 µs**. Its approximate calibration points are 620 µs → 0°, 1520 µs → 90°, and 2420 µs → 180°. These are approximate responses, so set practical limits while observing the actual linkage and avoid pressing the horn against a stop. A normal servo pulse train repeats at 50 Hz.

```text
Regulated 4–6 V supply +   ─── red V+
Supply ground              ─── black GND ─── controller ground
Controller servo-pulse pin ─── white SIGNAL
```

> [!WARNING]
> Parallax says current may briefly reach **500 mA or more** under load. Size the supply and regulator for all servos that may move together, and keep motor current off the controller's I/O pin or small logic supply. Connect the controller ground to the servo supply ground for a valid signal reference.

## Revision note

The 900-00005 sold now uses digital internal control but still accepts an ordinary servo pulse input. It is not a serial or digital-bus servo. The older analog 900-00005 has a separate version 2.2 product guide; use that guide when identifying an older unit.

## Sources

- [Parallax 900-00005 product details](https://www.parallax.com/products/parallax-standard-servo/)
- [Parallax wiring example for the 900-00005](https://learn.parallax.com/courses/hacker-port-expansion/lessons/standard-servo-pen-lifter/)
