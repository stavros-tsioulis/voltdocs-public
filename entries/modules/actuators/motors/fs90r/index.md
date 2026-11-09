## Overview

The **FS90R** is a FEETECH analog, continuous-rotation micro servo. Its control pulses set rotation direction and approximate speed; they do **not** select an angular position. It suits small driven wheels and other mechanisms that need a compact geared motor with a servo-style control interface.

## Quick reference

| Parameter | 4.8 V | 6 V | Notes |
|---|---:|---:|---|
| No-load speed | 80 RPM | 100 RPM | Manufacturer test values |
| No-load running current | 110 mA | 130 mA | Average |
| Peak stall torque | 1.3 kg·cm | 1.5 kg·cm | Shaft blocked |
| Stall current | 700 mA | 800 mA | Size the supply for this condition |
| Idle current, stopped | 5 mA | 6 mA | Manufacturer test values |

The specified supply range is **4.8–6 V**. The body measures 22.5 × 12.1 × 27.7 mm and weighs 9 ± 0.2 g in the cited V1.0 specification. It has plastic nylon/POM gears, a 21-tooth output spline, and a 250 ± 5 mm cable. It is not splash resistant.

## Connections

```pinout
ic
```

The diagram names the three **electrical functions**. Its numbers are logical identifiers, not verified connector cavity positions; check the actual cable or mating connector before applying power.

| Connection | Purpose |
|---|---|
| `GND` | Servo supply return and controller signal reference |
| `V+` | Regulated 4.8–6 V motor and electronics supply |
| `SIGNAL` | RC servo control pulse input |

## Control and wiring

A pulse near **1500 µs** commands stop. Per FEETECH's V1.0 specification, shorter pulses command clockwise rotation and longer pulses counterclockwise rotation; the stated control range is 700–2300 µs, with a 90 µs dead band. Start near the stop pulse and adjust for the particular unit and load. There is no position feedback in this interface.

FEETECH's later catalog lists a narrower **1200–1800 µs** continuous-rotation range for FS-90R0-C001. Treat the wide V1.0 range as revision-specific and verify the response of the supplied servo before using extreme pulse widths.

```text
Regulated 4.8–6 V supply +  ─── V+
Supply ground                ─── GND ─── controller ground
Controller servo-pulse pin   ─── SIGNAL
```

> [!WARNING]
> Provide a supply that can tolerate at least the specified 800 mA stall current at 6 V per servo. Do not feed the motor supply through a GPIO pin. Connect controller and servo grounds so the signal has a common reference. Avoid holding the shaft stalled.

## Sources

- [FEETECH FS90R V1.0 specification](https://www.feetechrc.com/Data/feetechrc/upload/file/20200612/6372758615125319884103824.pdf)
- [FEETECH 2024 catalog, FS-90R0-C001](https://www.feetechrc.com/Data/feetechrc/upload/file/20240706/2024%E9%A3%9E%E7%89%B9%E5%AE%A3%E4%BC%A0%E5%86%8C.pdf)
