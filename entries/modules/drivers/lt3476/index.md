## Overview

The **LT3476** integrates four constant-current DC/DC LED channels with **1.5 A, 36 V internal NPN switches**. Each channel has its own high-side current-sense pair, analog current adjustment, compensation node, and PWM dimming input. The IC supply `VIN` operates from **2.8–16 V**; the 36 V switch and sense-pin ratings do not raise the allowed VIN voltage. Depending on the external circuit, channels can be arranged for buck, boost, or buck-boost conversion. This entry covers the **UHF 38-lead QFN** package and exposed ground pad.

## QFN-38 lead map

| Lead(s) | Signal | Function |
|---|---|---|
| 1, 38, 13, 12 | `VC1`, `VC2`, `VC3`, `VC4` | Error-amplifier compensation nodes |
| 2, 5, 8, 11 | `LED1`–`LED4` | LED-side current-sense inputs |
| 3, 4, 9, 10 | `CAP1`–`CAP4` | Capacitor-side current-sense inputs |
| 6 | `RT` | Resistor to ground programs switching frequency |
| 7 | `REF` | 1.05 V reference output; bypass to ground |
| 14, 15, 36, 37 | `VADJ4`, `VADJ3`, `VADJ2`, `VADJ1` | Per-channel analog LED-current adjustment |
| 16, 17, 34, 35 | `PWM4`, `PWM3`, `PWM2`, `PWM1` | Independent channel dimming inputs |
| 18 | `SHDN` | Master shutdown input; high enables the IC |
| 19–21, 30–32 | `NC` | Unused leads; may connect to ground for heat spreading |
| 22, 23 / 24, 25 | `SW4` / `SW3` | Internal switch nodes for channels 4 and 3 |
| 26, 27 / 28, 29 | `SW2` / `SW1` | Internal switch nodes for channels 2 and 1 |
| 33 | `VIN` | 2.8–16 V IC supply; bypass locally |
| Exposed pad 39 | `GND` | Electrical and thermal ground; solder to ground plane |

The repeated SW leads for each channel are internally connected. Keep each switch trace compact and connect it to the channel's external inductor and Schottky rectifier according to the selected topology.

## LED current and dimming

Connect each `CAPn` and `LEDn` pair directly across that channel's external current-sense resistor. At full scale with `VADJn` tied to `REF`, the nominal sense threshold is **105 mV**, so the approximate LED current is **0.105 V / R(SENSE)**. A **0.1 Ω** resistor gives approximately **1.05 A**; switch-current limits, duty cycle, inductor ripple, and heat dissipation also constrain the usable load. Lower `VADJn` settings reduce the current threshold. Drive `PWMn` low to suspend switching for that channel while its compensation node retains state for a rapid restart.

Use a resistor at `RT` for the **200 kHz–2 MHz** switching range and bypass `REF` and `VIN` as the datasheet shows. Solder pad 39 to the ground plane for electrical return and heat removal. The E and I temperature grades have different guaranteed ranges; check the exact order code. See the [LT3476 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/3476fb.pdf) for complete application circuits and PCB guidance.
