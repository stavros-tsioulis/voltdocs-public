## Overview

The **LTC3440** is an Analog Devices synchronous buck-boost converter. A single inductor lets it regulate while a battery voltage moves above, below, or through the selected output voltage. Its specified input and adjustable output ranges are both 2.5–5.5 V. It can supply up to 600 mA under the datasheet's stated conditions, and its oscillator is programmable from 300 kHz to 2 MHz.

It is offered in **10-lead MSOP** (`LTC3440EMS`) and **10-lead DFN** (`LTC3440EDD`) packages. The [LTC3440 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/3440fd.pdf) includes package drawings, pin functions, and a 3.3 V / 600 mA Li-ion example.

## Pinout (10-lead MSOP, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `RT` | Timing resistor input; sets the free-running frequency. |
| 2 | `MODE/SYNC` | High selects Burst Mode, low selects fixed-frequency operation, or apply a synchronization clock. |
| 3 | `SW1` | First inductor and internal-switch node. |
| 4 | `SW2` | Second inductor and internal-switch node. |
| 5 | `GND` | Signal and power ground. |
| 6 | `VOUT` | Regulated output; bypass to ground. |
| 7 | `VIN` | 2.5–5.5 V input supply; bypass close to ground. |
| 8 | `SHDN/SS` | Shutdown and soft-start control; grounding shuts down the converter. |
| 9 | `FB` | Output feedback from the resistor divider; nominal 1.22 V reference. |
| 10 | `VC` | Error-amplifier output for loop compensation. |

The **DFN** has the same ten numbered signals plus an exposed pad (pin 11) that must be soldered and connected to ground. The MSOP package has no exposed pad.

## Basic connection

Connect one inductor between `SW1` and `SW2`. Bypass `VIN` and `VOUT` separately to ground, and place their capacitors close to the device. Connect an output-to-ground resistor divider to `FB`; nominally, `VOUT = 1.22 V × (1 + Rtop/Rbottom)`. Connect the compensation network between `VC` and `FB` using the datasheet's design procedure. A resistor from `RT` to ground selects the switching frequency.

Drive `SHDN/SS` above 1.5 V to enable the device; more than 2.5 V ensures soft-start no longer clamps the error amplifier. `MODE/SYNC` high enables low-current Burst Mode, while low selects fixed-frequency PWM. The datasheet's 3.3 V example uses a 10 µH inductor and specifies its supporting resistor and capacitor values.

For outputs above 4.3 V, Analog Devices requires a Schottky diode from `SW2` to `VOUT` to limit the switch-node voltage. Use the datasheet's component-selection and PCB-layout guidance for the intended input and load range.
