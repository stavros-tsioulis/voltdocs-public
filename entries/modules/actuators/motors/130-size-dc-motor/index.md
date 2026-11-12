## Overview

A **130-size motor** is a compact two-terminal brushed DC motor form factor used in small gearboxes, toys, and prototypes. The frame size does **not** determine its rated voltage or current. For a concrete reference, Pololu's **item 1117** is a 130-size motor with a 3–12 V recommended operating range. At 6 V, Pololu lists about 11,500 rpm no-load speed, 70 mA no-load current, and 800 mA stall current. Other 130-size windings can differ substantially.

## Quick reference

| Property | Value | Scope |
|---|---:|---|
| Motor type | Brushed DC | Two electrical terminals |
| Supply | 3–12 V recommended | Pololu item 1117 only |
| No-load speed | Approximately 11,500 rpm at 6 V | Pololu item 1117 only |
| No-load current | Approximately 70 mA at 6 V | Pololu item 1117 only |
| Stall current | Approximately 800 mA at 6 V | Pololu item 1117 only |

## Connections and use

Apply DC across the two motor terminals. Reverse their polarity to reverse rotation. A suitable motor driver must handle start and stall current; a microcontroller pin cannot supply it. Use a driver with flyback handling and add supply decoupling near the driver. Avoid holding the shaft stalled because current and heating rise rapidly. If the motor has an attached gearbox, use the gearbox output ratings rather than bare-shaft speed.

Check the exact motor's label or datasheet before choosing voltage, driver current, mounting, and shaft coupling. The example figures above are not a generic 130-size rating.

## Sources

- [Pololu 130-size motor, item 1117](https://www.pololu.com/product/1117/), representative voltage, speed, and current data.
