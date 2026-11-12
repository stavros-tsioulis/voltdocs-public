## Overview

The **DRV8801** is a brushed-DC motor driver with one full H-bridge, a PHASE/ENABLE control interface, two decay-mode inputs, and a proportional current-sense voltage output. The 16-pin RTY WQFN package has an exposed thermal pad. TI also offers a 16-pin PWP HTSSOP; its pin numbers differ from the RTY package shown here.

Use an 8–38 V supply on `VBB`, with local ceramic and bulk bypass capacitors. The bridge can deliver up to 2.8 A peak; continuous current depends on the board's thermal design. Connect the motor between `OUT+` and `OUT−`.

## Pinout (DRV8801 RTY WQFN, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `PHASE` | Direction input: high drives `OUT+` high and `OUT−` low when enabled. |
| 2, 12 | `GND` | Device ground. |
| 3 | `nSLEEP` | Active-low sleep input; pull high for normal operation. |
| 4 | `ENABLE` | Bridge enable and PWM input. |
| 5 | `MODE2` | Selects high-side or low-side recirculation in slow decay. |
| 6 | `OUT+` | First motor terminal. |
| 7 | `SENSE` | Bridge current return; connect a low-value sense resistor to ground. |
| 8 | `VBB` | Motor supply; bypass locally to ground. |
| 9 | `OUT−` | Second motor terminal. |
| 10, 11 | `CP1`, `CP2` | Charge-pump flying-capacitor terminals; connect a 0.1 µF capacitor between them. |
| 13 | `VCP` | Charge-pump reservoir; connect a 0.1 µF capacitor to `VBB`. |
| 14 | `VPROPI` | Analog voltage proportional to positive `SENSE` voltage. |
| 15 | `nFAULT` | Active-low, open-drain fault output; requires an external pull-up. |
| 16 | `MODE1` | Selects fast or slow current decay. |
| Pad | `PowerPAD` | Exposed thermal pad; solder to the ground plane. |

The [TI datasheet](https://www.ti.com/lit/ds/symlink/drv8801.pdf) lists the RTY and PWP pin tables separately. Check the package before transferring any pin numbers to a schematic.

## Control and current sensing

With `nSLEEP` high and `ENABLE` high, `PHASE` selects motor direction. With `ENABLE` low, `MODE1` and `MODE2` determine the bridge's recirculation behavior. In particular, `MODE1` high selects slow decay, which can brake the motor; there is no separate `BRAKE` pin. Allow about 1 ms after waking the device before applying PWM so the charge pump can stabilize.

The `SENSE` resistor establishes a current threshold and produces the voltage measured by `VPROPI`. TI specifies approximately `VPROPI = 5 × VSENSE` for positive sense voltage. `VPROPI` is a voltage output, so it does not need a resistor to ground to create a voltage. TI recommends an RC filter when sampling this output with an ADC. The output falls to 0 V during slow-decay recirculation. Keeping the sense-resistor ground return short improves measurement accuracy.

## Design notes

- Place a 0.1 µF ceramic capacitor between `CP1` and `CP2`, and another between `VCP` and `VBB`.
- Place a 0.1 µF ceramic capacitor and suitable bulk capacitance close to `VBB` and ground. Size the bulk capacitor for the motor current, supply impedance, and acceptable ripple.
- Connect `nFAULT` to a logic supply through a pull-up resistor if fault reporting is needed; it is not valid while the device is asleep.
- Follow TI's layout guidance for the exposed pad and heat spreading. The 2.8 A figure is a peak capability, not a guaranteed continuous current on every board.
