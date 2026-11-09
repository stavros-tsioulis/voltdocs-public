## Overview

The **TowerPro MG90S** is a small digital **position** servo with a metal gear train and a JR-style three-wire connector. It responds to RC servo position pulses and holds a commanded angle within its mechanical travel. TowerPro lists a 22.8 × 12.2 × 28.5 mm body, a 13.4 g weight, a 25 cm cable and a 1 µs dead band.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Stated operating voltage | 4.8 V | TowerPro product page |
| Stall torque | 1.8 kg·cm | At 4.8 V |
| No-load speed per 60° | 0.10 s | At 4.8 V |
| No-load speed per 60° | 0.08 s | At 6.0 V, as separately published |
| Stall torque | 2.2 kg·cm | At 6.6 V, as separately published |
| Operating temperature | 0–55 °C | Product page |

TowerPro's page states **“Operating voltage: 4.8V”** while also giving performance figures at 6.0 and 6.6 V. Those test points do not establish an explicit supported voltage range. Use 4.8 V when a higher permitted supply voltage has not been verified for the exact unit.

## Connections

```pinout
ic
```

The pinout shows the three **electrical functions**. Its numbers are logical identifiers, not verified connector cavity positions or wire colors. Check the actual cable and mating header before connecting power.

| Connection | Purpose |
|---|---|
| `GND` | Servo supply return and signal reference |
| `V+` | Servo supply; use 4.8 V unless the exact unit is verified for more |
| `SIGNAL` | RC servo position-control pulse input |

## Control and wiring

Use a receiver or controller that generates ordinary servo position pulses. Start around the controller's neutral command, then increase travel while observing the horn and linkage. TowerPro's page does not specify pulse endpoints or a guaranteed travel angle; set limits for the assembled mechanism. Stall torque is a momentary blocked-shaft figure, not a continuous load rating.

```text
Verified servo supply +    ─── V+
Supply ground              ─── GND ─── controller ground
Controller servo-pulse pin ─── SIGNAL
```

> [!WARNING]
> Use a separate supply sized for the servo load and connect its ground to the controller ground. Do not route servo motor power through a GPIO pin. TowerPro does not give a stall-current value on the cited product page, so allow current margin and measure the installed load before sizing a multi-servo supply.

## Source

- [TowerPro MG90S product specifications](https://towerpro.com.tw/product/mg90s-3/)
