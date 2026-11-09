## Overview

The **PRTR5V0U2X** is a Nexperia rail-to-rail ESD protection array for **two high-speed signal lines**. Each line is steered toward the positive supply or ground during a transient, and an additional internal ESD diode protects the supply rail even when it is unpowered. Its low I/O capacitance suits USB 2.0 and other fast interfaces.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Reverse standoff voltage, $V_{RWM}$ | 5.5 V max | Device rating |
| I/O-to-ground capacitance | 1 pF typ; 1.5 pF max | Each I/O at 0 V, 1 MHz, 25 °C |
| I/O-to-I/O capacitance | 0.6 pF typ | 0 V, 1 MHz, 25 °C |
| Supply-to-ground capacitance | 16 pF typ | VCC at 0 V, 1 MHz, 25 °C |
| Reverse current | <1 nA typ; 100 nA max | 3 V reverse bias, 25 °C |
| IEC 61000-4-2 contact discharge | ±8 kV | ESD compliance rating |
| Positive clamping voltage | 17 V typ | 2.5 A, 8/20 µs pulse, 25 °C |
| Negative clamping voltage | −4 V typ | −2.2 A, 8/20 µs pulse, 25 °C |

## Pin configuration

```pinout
ic
```

| Pin | Name | Connection |
|---|---|---|
| 1 | GND | Short return to ground plane |
| 2 | I/O 1 | First protected signal line |
| 3 | I/O 2 | Second protected signal line |
| 4 | VCC | Positive supply rail |

## Application

Connect the two I/O pins to the lines being protected, VCC to their positive rail, and GND to a low-inductance ground return. Place the package close to the exposed connector. Keep the route from connector to protection device short and avoid making the ground return a long trace. The **1 pF** figure is the capacitance from an I/O pin to ground; the supply pin has a higher **16 pF typical** capacitance.

The device is a **passive diode array**, not a regulator or logic IC. The supply connection gives positive transients a path into the rail, so account for where the rail's surge charge goes. The internal rail diode also provides protection when VCC is unavailable.

## Common mistakes

- **Leaving VCC unconnected.** The rail-to-rail steering network expects a supply-rail connection.
- **Swapping an I/O pin with GND or VCC.** The four pins have distinct roles; use the SOT143B pin-1 orientation.
- **Applying the 1 pF I/O figure to VCC.** The supply-to-ground capacitance is 16 pF typical.

## Source

- [Nexperia PRTR5V0U2X datasheet](https://assets.nexperia.com/documents/data-sheet/PRTR5V0U2X.pdf).
