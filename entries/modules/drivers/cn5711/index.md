## Overview

The **CN5711** is a linear constant-current LED driver for a 2.8–6 V supply. Its internal power transistor sources a programmed current to an LED whose cathode returns to ground. An external resistor at `ISET` sets up to 1.5 A of LED current. `CE` enables the output and accepts PWM dimming below 2 kHz. The IC reduces current as junction temperature approaches about 135 °C.

Unlike a switching buck driver, a linear driver dissipates the excess supply voltage as heat. The LED forward voltage, programmed current, ambient temperature, and PCB copper area all affect the sustainable current.

## Quick reference

| Parameter | Value |
|---|---|
| Package | eSOP-8 with exposed ground pad |
| Supply voltage | 2.8–6 V |
| Programmed LED current | Up to 1.5 A, with ±5% current accuracy |
| Typical dropout at 1.5 A | 0.37 V |
| Current-set relation | `I_LED [A] ≈ 1800 / R_ISET [Ω]` |
| PWM dimming at `CE` | Frequency below 2 kHz |
| Operating ambient temperature | −40 to +85 °C |

## Pinout (eSOP-8, top view)

```text
           ┌──────────────┐
     ISET  │ 1          8 │ CE
      GND  │ 2          7 │ NC
      VCC  │ 3          6 │ LED
      VCC  │ 4          5 │ LED
           └──────────────┘
             EP → GND
```

| Pin | Name | Function |
|---|---|---|
| 1 | `ISET` | Current-programming resistor to ground. |
| 2 | `GND` | Supply return. |
| 3, 4 | `VCC` | Connect both pins to the 2.8–6 V supply. |
| 5, 6 | `LED` | Connect both pins to the LED anode; LED cathode goes to ground. |
| 7 | `NC` | No connection. |
| 8 | `CE` | High enables, low disables; PWM dimming input. |
| Exposed pad | `GND` | Solder to ground copper for thermal conduction. |

## Setting current and checking heat

Connect `R_ISET` between pin 1 and ground. The datasheet gives `I_LED [A] ≈ 1800 / R_ISET [Ω]`; for 1 A, use about **1.8 kΩ**. Place the resistor close to `ISET` and keep parasitic capacitance small. The datasheet limits `R_ISET` to 30 kΩ.

Estimate IC dissipation as `P ≈ (VCC − V_LED) × I_LED`. For example, a 5 V supply, 3 V LED, and 0.5 A setting dissipate about 1 W in the driver. Check the resulting junction temperature and use ample ground copper and thermal vias. Solder the exposed pad to ground; omitting it increases thermal resistance and reduces usable current.

For brightness control, drive `CE` with PWM below 2 kHz, or use the datasheet's external-transistor/potentiometer current-set circuits. `CE` low shuts the IC down. The CN5711's thermal regulation reduces LED current near 135 °C rather than maintaining the programmed value under excessive heat.

Source: [Consonance CN5711 datasheet](https://w2.electrodragon.com/Chip-cn-dat/CONSONANCE-dat/CN5711-dat/CN5711-DS.pdf).
