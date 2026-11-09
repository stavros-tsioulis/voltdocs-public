## Overview

The **HS-311** is a Hitec standard-size analog **position** servo. Its internal electronics drive the output shaft toward the position requested by an RC servo pulse. Hitec specifies a three-pole brushed ferrite motor, nylon resin gears, and a 24-tooth output spline. It is suited to steering, linkages, and other mechanisms that need controlled angular motion.

## Quick reference

| Parameter | At 4.8 V | At 6 V |
|---|---:|---:|
| Maximum torque | 3.0 kg·cm | 3.7 kg·cm |
| Speed per 60° | 0.19 s | 0.15 s |

The rated supply range is **4.8–6.0 V**. Hitec also lists 7.7 mA idle current, 180 mA no-load operating current, 800 mA stall current, and a 5 µs dead band. Its body is 40.0 × 20.0 × 36.5 mm and its mass is 43 g. The product page does not give separate test voltages for the three current figures, so they should not be treated as voltage-specific curves.

## Connections

```pinout
ic
```

The diagram shows the three **electrical functions**. Its numbers are logical identifiers, not verified connector cavity positions; confirm the actual cable and mating connector orientation before applying power.

| Connection | Purpose |
|---|---|
| `GND` | Servo supply return and signal reference |
| `V+` | Regulated 4.8–6 V supply |
| `SIGNAL` | Position-control RC servo pulse input |

## Control and wiring

Use a controller or RC receiver that generates servo position pulses. Begin at the controller's neutral position and increase travel gradually while watching for mechanical end stops. The cited HS-311 product page does not specify pulse-width endpoints or a guaranteed total travel angle, so set those limits for the actual linkage and servo.

```text
Regulated 4.8–6 V supply +  ─── V+
Supply ground                ─── GND ─── controller ground
Controller servo-pulse pin   ─── SIGNAL
```

> [!WARNING]
> Size the servo supply for at least the listed 800 mA stall current per servo and keep that motor current off the controller GPIO. Share the supply ground with the pulse source. A linkage jam can hold the servo at stall and overheat the motor or gears.

The HS-311 is a positional servo; a continuous-rotation servo is a different control device. Check the 24-tooth spline before choosing horns and avoid forcing the resin gears past a mechanical stop.

## Source

- [Hitec HS-311 product specifications](https://hitecrcd.com/hs-311-standard-economy-servo/)
