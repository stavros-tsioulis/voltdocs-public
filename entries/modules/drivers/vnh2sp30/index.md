## Overview

The **VNH2SP30-E** is an STMicroelectronics full-bridge driver for brushed DC motors and automotive actuators. Its MultiPowerSO-30 package combines two high-side and two low-side power switches with current sensing, fault diagnostics, and thermal and supply protection. The recommended operating supply is **5.5–16 V** and PWM operation is specified up to **20 kHz**. ST lists **30 A** as an absolute maximum continuous output current; the usable motor current depends on PCB copper, heatsinking, ambient temperature, and duty cycle.

## MultiPowerSO-30 pinout

The pin numbering below is for the **bare IC, top view**. Nine numbered leads are not connected. The three exposed heat slugs are **electrical power connections**, not a common ground pad.

| Pin(s) | Signal | Function |
|---|---|---|
| 1, 25, 30 and heat slug 3 | `OUTA` | Motor output A |
| 3, 13, 23 and heat slug 1 | `VCC` | Motor supply |
| 15, 16, 21 and heat slug 2 | `OUTB` | Motor output B |
| 26–28 | `GNDA` | Low-side A power ground |
| 18–20 | `GNDB` | Low-side B power ground; connect externally to GNDA |
| 5 / 11 | `INA` / `INB` | Direction and brake selection |
| 6 / 10 | `ENA/DIAGA` / `ENB/DIAGB` | Open-drain enable and fault status for each leg |
| 8 | `PWM` | Low-side switch PWM control |
| 9 | `CS` | Analog current-sense current output |
| 2, 4, 7, 12, 14, 17, 22, 24, 29 | `NC` | No internal connection |

## Control and sensing

Connect each `ENx/DIAGx` pin to an **external pull-up**. Pulling it low disables that bridge leg; the IC also pulls it low when reporting a fault. `INA` and `INB` select forward, reverse, or braking states according to ST's truth table. A low level at `PWM` turns **both low-side switches off**, so its exact motor behavior depends on the direction inputs and active high-side switches. Do not assume it always brakes to ground.

`CS` sources a current proportional to motor current. Convert it to a voltage with an external resistor and use the datasheet's current-sense ratio and tolerance for the operating range. The sense output does not replace overcurrent and thermal design of the motor system.

Connect GNDA and GNDB together externally, provide low-impedance supply bypassing, and route motor current through sufficient copper. The `VCC`, `OUTA`, and `OUTB` heat slugs must go to their respective nets while providing the intended heat spreading. Carrier boards and shields have their own connectors and thermal limits; use their schematics for board-level wiring. See the [ST VNH2SP30-E datasheet](https://www.st.com/resource/en/datasheet/vnh2sp30-e.pdf) for the package drawing, truth tables, and thermal calculations.
