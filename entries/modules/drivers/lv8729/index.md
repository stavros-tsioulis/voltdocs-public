## Overview

The **LV8729V** is an onsemi PWM current-controlled bipolar stepper driver IC in a **44-lead SSOP44K** package with an exposed thermal pad. It supports eight excitation modes from full step to **1/128 microstepping**, selected by three `MD` inputs. The bare IC operates from a **9–32 V** motor supply. Its **1.8 A output-current figure is an absolute maximum**, so usable continuous current must be set from the motor, sense resistors, and thermal design. This page documents the IC leads, not a particular StepStick-style carrier connector.

## SSOP44K lead map

The package has leads 1–22 down the left edge and 44–23 down the right edge in top view.

| Leads | Signals | Purpose |
|---|---|---|
| 1 | `VM` | Motor supply for internal circuitry |
| 3, 5 | `VREG2`, `VREG1` | Internal regulator outputs; bypass per application circuit |
| 6 | `ST` | Chip standby control; low enters standby |
| 7–9 | `MD1`, `MD2`, `MD3` | Excitation and microstep mode selection |
| 10, 11 | `OE`, `RST` | Output enable and sequence reset controls |
| 13, 14 | `FR`, `STP` | Direction selection and step-clock input |
| 15, 16 | `OSC1`, `OSC2` | Chopper and hold-current timing capacitor connections |
| 18–20 | `EMO`, `DOWN`, `MO` | Error, hold-current, and excitation-position monitor outputs |
| 21, 22 | `VREF`, `SGND` | Current reference and signal ground |
| 23, 24 / 32, 33 | `OUT2B` / `OUT2A` | Winding 2 outputs |
| 25 / 42 | `PGND2` / `PGND1` | Power grounds |
| 28, 29 / 38, 39 | `VM2` / `VM1` | Motor supply pins for the two bridge sections |
| 30, 31 / 36, 37 | `RF2` / `RF1` | External current-sense resistor connections |
| 34, 35 / 43, 44 | `OUT1B` / `OUT1A` | Winding 1 outputs |
| 2, 4, 12, 17, 26, 27, 40, 41 | `NC` | No internal connection |

Connect the supply and power-ground leads as the onsemi application circuit shows. The current limit depends on **VREF and the actual RF1/RF2 sense resistors**; a carrier-board potentiometer and resistor values cannot be inferred from the IC pinout. The datasheet specifies **0–5 V** for digital control inputs and **0–3 V** at VREF, rather than a separate VDD logic-supply pin.

## Use and layout

Drive `STP` with step pulses and use `FR` for direction. Set `MD1`–`MD3` to the required excitation mode using the datasheet's mode table. `ST`, `OE`, and `RST` must have defined logic levels for the desired operating state. The driver has internal input pull-downs, but board-level pull networks may alter the defaults.

Place current-sense resistors and regulator/oscillator capacitors close to their leads, provide local bulk and ceramic motor-supply bypassing, and solder the exposed pad to a suitable copper heat-spreading area. The package's 1.8 A limit does not establish a safe continuous current on every PCB. For a StepStick-style carrier, read its schematic and current-setting instructions before plugging it into another driver's socket.

See the [onsemi LV8729V datasheet](https://www.onsemi.com/pub/Collateral/LV8729VJP-D.PDF) for the lead drawing, excitation mode table, application circuit, and thermal limits.
