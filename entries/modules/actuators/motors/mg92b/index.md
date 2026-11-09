## Overview

The **TowerPro MG92B** is a compact digital **position** servo with metal gears, two ball bearings, and an alloy middle case. It is intended for small mechanisms that need fast angular movement and more torque than a plastic-gear micro servo. Its JR-style plug fits common JR and Futaba receiver headers.

## Quick reference

| Parameter | At 5 V | At 6 V |
|---|---:|---:|
| Stall torque | 3.1 kg·cm | 3.5 kg·cm |
| No-load speed per 60° | 0.13 s | 0.08 s |

The rated operating voltage is **5.0–6.6 V**. TowerPro specifies a 22.8 × 12 × 31 mm body, 13.8 g weight, 25 cm lead, 1 µs dead band and 0–55 °C temperature range. The 3.5 kg·cm figure is **stall torque**, not a continuous load rating.

## Connections

```pinout
ic
```

The diagram gives the three required **electrical functions**. Its pin numbers are logical identifiers, not verified connector cavity positions or wire colors. Check the actual plug and mating header before powering the servo.

| Connection | Purpose |
|---|---|
| `GND` | Supply return and controller signal reference |
| `V+` | Regulated 5.0–6.6 V servo supply |
| `SIGNAL` | RC servo position-control pulses |

## Control and wiring

Send the MG92B position pulses from an RC receiver or servo-capable controller. Begin near the controller's center setting and increase travel gradually while checking the linkage. TowerPro's product page does not state pulse width endpoints or a guaranteed angular travel, so set those limits on the actual unit. Holding the output against a mechanical stop can heat the motor and damage the gears.

```text
Regulated 5.0–6.6 V supply + ─── V+
Supply ground                 ─── GND ─── controller ground
Controller servo-pulse pin    ─── SIGNAL
```

> [!WARNING]
> Power the servo from a supply sized for its mechanical load, not from a controller GPIO. TowerPro does not publish an MG92B stall-current figure on the cited page, so allow current margin and measure the assembled load if sizing a shared supply. Connect the controller and servo grounds.

## Source

- [TowerPro MG92B product specifications](https://towerpro.com.tw/product/mg92b/)
