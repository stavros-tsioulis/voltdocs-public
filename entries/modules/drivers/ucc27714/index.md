## Overview

The **UCC27714** is a 600 V high-side and low-side gate driver for MOSFETs or IGBTs. Its separate `HI` and `LI` inputs control the floating `HO` and ground-referenced `LO` outputs. Each output can source or sink 4 A peak at a 15 V bias supply. The channels have separate undervoltage lockout, while the logic ground (`VSS`) and low-side driver return (`COM`) are separate pins.

## Quick reference

| Parameter | Value |
|---|---|
| Package | 14-pin SOIC (D) |
| `VDD` and `HB−HS` recommended bias | 10–17 V |
| `HS` recommended operating range | −8 to +600 V, with the specified bias conditions |
| Peak source/sink current | 4 A per output at 15 V bias; pulsed rating |
| Input-to-output propagation delay | 90 ns nominal, 125 ns maximum |
| Channel delay matching | 20 ns maximum |
| Junction temperature | −40 to +125 °C |

## Pinout (SOIC-14, top view)

```text
          ┌───────────────┐
      HI  │ 1          14 │ NC
      LI  │ 2          13 │ HB
     VSS  │ 3          12 │ HO
   EN/NC  │ 4          11 │ HS
     COM  │ 5          10 │ NC
      LO  │ 6           9 │ NC
     VDD  │ 7           8 │ NC
          └───────────────┘
```

| Pin | Name | Function |
|---|---|---|
| 1 | `HI` | High-side logic input, in phase with `HO`. |
| 2 | `LI` | Low-side logic input, in phase with `LO`. |
| 3 | `VSS` | Logic ground reference. |
| 4 | `EN/NC` | Optional enable; low disables both outputs, while high or floating enables them. |
| 5 | `COM` | Low-side driver power return. |
| 6 | `LO` | Low-side gate output, referenced to `COM`. |
| 7 | `VDD` | Logic and low-side driver bias input. |
| 8–10, 14 | `NC` | No internal connection. |
| 11 | `HS` | High-side floating return and switch node. |
| 12 | `HO` | High-side gate output, referenced to `HS`. |
| 13 | `HB` | High-side floating supply; bootstrap capacitor to `HS`. |

## Wiring and operation

- Place the `VDD` bypass capacitor near pins 7 and 3. TI calls for a typical 1 µF surface-mount capacitor from `VDD` to `VSS`; if `COM` and `VSS` are separated by a shunt, also bypass `VDD` to `COM` as the datasheet describes. Size the bulk supply capacitance for the gate charge and switching rate.
- Place the bootstrap capacitor close to `HB` and `HS` and supply it through a suitable diode from `VDD`. Size it for the high-side gate charge and expected on time.
- `HI` and `LI` have internal pull-downs, so an open input holds its corresponding output low. `EN/NC` has an internal pull-up: driving it low disables both outputs; leaving it open enables normal input control.
- The two inputs are independent. **The IC does not provide cross-conduction prevention**: both outputs can be high when both inputs are high. Generate the required dead time in the controller for a half-bridge.
- Use 10–17 V as the recommended supply range. The 20 V value in absolute maximum ratings is a stress limit, not an operating set point.

Source: [Texas Instruments UCC27714 datasheet](https://www.ti.com/lit/ds/symlink/ucc27714.pdf).
