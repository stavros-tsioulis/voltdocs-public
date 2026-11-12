## Overview

The **HV9911** controls a single-switch LED converter in buck, boost, buck-boost, or SEPIC topology. Its internal high-voltage regulator accepts 9–250 V at `VIN` and produces approximately 7.75 V at `VDD`. A peak-current control loop and transconductance error amplifier regulate LED current through external MOSFET, inductor, diode, sense resistor, and compensation components. The output-current reference is set at `IREF`; `PWMD` supplies on/off PWM dimming.

## Quick reference

| Parameter | Value |
|---|---|
| Package | 16-lead SOIC (HV9911NG-G) |
| Regulator input range | 9–250 V, subject to regulator power dissipation |
| Gate driver | 0.2 A source / 0.4 A sink |
| Internal `VDD` | 7.75 V typical |
| Reference | 1.25 V typical at `REF` |
| Control modes | Constant frequency or constant off-time |
| Operating ambient temperature | −40 to +85 °C |

## Pinout (SOIC-16, top view)

```text
           ┌───────────────┐
      VIN  │ 1          16 │ FDBK
      VDD  │ 2          15 │ IREF
     GATE  │ 3          14 │ COMP
      GND  │ 4          13 │ PWMD
       CS  │ 5          12 │ OVP
       SC  │ 6          11 │ FAULT
       RT  │ 7          10 │ REF
     SYNC  │ 8           9 │ CLIM
           └───────────────┘
```

| Pin | Name | Function |
|---|---|---|
| 1 | `VIN` | High-voltage regulator input. |
| 2 | `VDD` | Regulated internal supply; bypass to ground. |
| 3 | `GATE` | External MOSFET gate output. |
| 4 | `GND` | Input and control return. |
| 5 | `CS` | MOSFET peak-current sense. |
| 6 | `SC` | Slope-compensation set pin. |
| 7 | `RT` | Frequency or off-time set pin. |
| 8 | `SYNC` | Oscillator synchronization input/output. |
| 9 | `CLIM` | Programmable input-current-limit threshold. |
| 10 | `REF` | 1.25 V reference output. |
| 11 | `FAULT` | Pulls low on output fault. |
| 12 | `OVP` | Output-overvoltage sense; 1.25 V threshold. |
| 13 | `PWMD` | High enables switching; low or floating disables it. |
| 14 | `COMP` | Closed-loop compensation node. |
| 15 | `IREF` | Output-current reference / analog dimming input. |
| 16 | `FDBK` | Output-current feedback input. |

## Design notes

- Bypass `VDD` to `GND` with at least 0.1 µF of low-ESR capacitance and `REF` with 10 nF to 0.22 µF, placed close to the pins. The internal regulator's dissipation increases with `VIN` and gate-drive current; the 250 V input rating is not automatically usable with every MOSFET and switching frequency.
- Set `RT` with a resistor to ground for constant-frequency operation or to `GATE` for constant off-time operation. Use `SC` for slope compensation where the chosen converter mode requires it.
- `IREF` sets the LED-current target and `FDBK` measures the external sense resistor. `CLIM` sets a separate MOSFET current limit. The external compensation and sense networks must be designed for the selected power stage.
- A high level on `PWMD` permits switching; low or floating turns it off. The datasheet describes PWM dimming up to a few kilohertz. `OVP` and `FAULT` support fault handling, but external circuitry may be required to disconnect the LED load in some topologies.

This controller can be connected to hazardous high-voltage supplies. Use the datasheet's creepage, clearance, thermal, and power-stage guidance for the intended input range.

Source: [Microchip HV9911 datasheet](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/20005580A.pdf).
