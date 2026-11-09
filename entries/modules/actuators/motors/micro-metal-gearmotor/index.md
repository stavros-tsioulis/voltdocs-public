## Overview

Pololu's **Micro Metal Gearmotor HP 6V** is a family of small, bidirectional brushed DC gearmotors with a 6 V high-power motor and precious-metal brushes. The metal gearbox has a 10 × 12 mm cross section and a 3 mm D-shaped output shaft. Versions differ in gear ratio, output speed and torque; some add an extended motor shaft or quadrature encoder. Identify the exact Pololu item number before selecting a driver or designing a load.

## Quick reference

| Property | Value |
|---|---|
| Rated motor voltage | 6 V |
| Motor stall current at 6 V | Approximately 1.6 A, extrapolated |
| Motor terminals | Two; reverse polarity to reverse rotation |
| Gear ratios | Multiple options from 5:1 to 1000:1 |
| Basic version feedback | None; encoder variants are separate products |

Example **no-encoder** HP 6V products at 6 V:

| Gear ratio | Pololu item | No-load output speed | Extrapolated stall torque |
|---|---:|---:|---:|
| 10:1 | #999 | 3100 RPM | 0.22 kg·cm |
| 75:1 | #2361 | 410 RPM | 1.3 kg·cm |
| 100:1 | #1101 | 310 RPM | 1.7 kg·cm |

The figures in the example table apply to the specified item numbers. Other gear ratios have different speed and torque, even though they use the same HP 6V motor. Pololu notes that stall values are theoretical and a sustained stall can damage the motor or gearbox.

## Motor terminals

```pinout
ic
```

The basic version has two motor terminals, here named `M1` and `M2` as electrical functions. They are not fixed positive and negative pins: reversing the applied polarity reverses the shaft direction. Their diagram numbers do not identify physical left and right terminal positions. Encoder variants have additional connections covered by their own product documentation.

## Drive and wiring

Connect both motor terminals to a brushed DC motor driver or H-bridge rated for the motor's startup and stall current. Apply the rated 6 V across the motor and use the driver's direction input to choose polarity. Speed can be adjusted with the motor driver's PWM control. A microcontroller pin cannot supply motor current directly.

```text
6 V supply ─── motor driver supply
Controller ── motor driver control inputs
Driver OUT1 ── M1
Driver OUT2 ── M2
```

> [!WARNING]
> Allow for approximately **1.6 A stall current per HP 6V motor** when choosing the driver and supply. Pololu recommends operating brushed motors at no more than about 25% of stall current for sustained loading, and warns that HP versions can suffer rapid thermal damage when stalled. Also keep gearbox loads below the limit for the selected ratio.

For closed-loop speed or position control, choose an encoder version or add an external sensor; the basic two-terminal motor does not report motion.

## Sources

- [Pololu Micro Metal Gearmotor family datasheet](https://www.pololu.com/file/0J1487/pololu-micro-metal-gearmotors_rev-6-0.pdf)
- [Pololu #2361 75:1 HP 6V product](https://www.pololu.com/product/2361)
