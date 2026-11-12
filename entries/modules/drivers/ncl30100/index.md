## Overview

The **NCL30100** is a peak-current, quasi-fixed-off-time LED driver **controller**. It drives an external N-channel MOSFET in a continuous-conduction-mode buck converter. The current-sense network sets the switch peak current, and an external capacitor sets the off time. The controller can also be used in non-isolated buck-boost designs.

The IC itself operates from **6.35 V to 18 V at VCC**. A higher LED input voltage requires an external bias circuit that keeps VCC within its rating; the input must not be connected directly to VCC above 18 V.

## Quick reference

| | |
|---|---|
| **Device** | NCL30100SNT1G |
| **Package** | Six-lead TSOP-6 |
| **VCC operating range** | 6.35–18 V |
| **Control** | Peak current with quasi-fixed off time |
| **Switching frequency** | Up to 700 kHz control-loop design range |
| **Power switch** | External N-channel MOSFET driven by `DRV` |
| **Timing** | External capacitor on `CT` |

## Pinout (TSOP-6, top view)

```
       ┌───────────┐
  CS ──│ 1       6 │── DRV
 GND ──│ 2       5 │── VCC
  CT ──│ 3       4 │── IVC
       └───────────┘
```

| Pin | Name | Function |
|---|---|---|
| 1 | `CS` | Current-sense input; an external resistor network sets the MOSFET peak-current threshold |
| 2 | `GND` | Controller ground |
| 3 | `CT` | Timing-capacitor connection that sets the switch off time |
| 4 | `IVC` | Input-voltage feedforward compensation input; injected current adjusts off time and peak current |
| 5 | `VCC` | Controller supply, limited to 18 V |
| 6 | `DRV` | Gate-drive output for the external N-channel MOSFET |

## Design notes

- Keep `VCC` within its 6.35–18 V operating range. The manufacturer's higher-voltage example uses external bias components to limit the IC supply.
- The `DRV` pin is a gate-drive output. The NCL30100 does not contain the power MOSFET or expose a switch-drain pin.
- Select the `CT` capacitor and current-sense network for the intended off time and peak current using the manufacturer's design equations.

[Source: onsemi NCL30100 datasheet](https://www.onsemi.com/download/data-sheet/pdf/ncl30100-d.pdf)
