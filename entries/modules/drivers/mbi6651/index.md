## Overview

The **MBI6651** is a Macroblock constant-current buck LED driver with an integrated switch. Macroblock specifies a **6–36 V** recommended supply range and **up to 1 A** output current. A resistor at `SEN` sets LED current, and the `DIM` input accepts PWM dimming. The control scheme is hysteretic PFM, so switching frequency varies with the circuit and operating point.

The device is available as **MBI6651GST** in SOT-23-6, **MBI6651GMS** in MSOP-8, and **MBI6651GSD** in TO-252-5. Their physical pin numbers differ. The [Macroblock datasheet](https://www.neumueller.com/datenblatt/macroblock/MBI6651%20Datasheet%20VB.00-EN.pdf) gives all three package drawings and a reference circuit; the [current product page](https://www.mblock.com.tw/en/Driver_ICs/LED_Driver_ICs/detail/57) confirms the 6–36 V range and 1 A rating.

## Package pinouts (top view)

| Signal | SOT-23-6 GST | MSOP-8 GMS | TO-252-5 GSD | Function |
|---|---:|---:|---:|---|
| `SW` | 1 | 4 | 1 | Internal power-switch output. |
| `GND` | 2 | 5, 6 | 3 | Control and switching-current return. |
| `DIM` | 3 | 3 | 2 | PWM dimming input; low disables current. |
| `SEN` | 4 | 2 | 4 | LED-current sense input. |
| `VIN` | 6 | 1 | 5 | 6–36 V input supply. |
| `NC` | 5 | 7, 8 | — | No internal connection. |
| Thermal pad | — | Ground | Ground | Connect to ground copper for heat dissipation. |

## Setting LED current

The nominal sense threshold is 0.1 V, so `ILED ≈ 0.1 V / RSEN`. For example, a 0.1 Ω sense resistor sets approximately 1 A. Choose its tolerance and power rating for the intended current. Place the resistor and sense trace as Macroblock shows, away from the switching loop.

Macroblock's reference circuit uses an inductor, a catch diode, the sense resistor, and input/output capacitors. The 96% efficiency figure in the datasheet is measured at 12 V input, 350 mA, and three LEDs; efficiency varies with the circuit. For PWM dimming, the datasheet characterizes 100 Hz–1 kHz operation. `DIM` has an internal pull-up, so leaving it open enables full-current operation; pulling it low turns the LEDs off.
