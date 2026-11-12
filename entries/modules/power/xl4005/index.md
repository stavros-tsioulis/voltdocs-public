## Overview

The **XL4005E1** is an XLSEMI non-synchronous buck converter in a TO-263-5L package. It accepts 5–32 V and offers an adjustable 0.8–30 V output with a nominal 300 kHz switching frequency. XLSEMI specifies up to 5 A output capability; the usable current depends on the inductor, diode, capacitors, PCB copper, input/output voltages, and cooling.

The [XLSEMI datasheet](https://www.xlsemi.com/datasheet/XL4005-EN.pdf) includes the top-view package drawing, pin table, and a 24 V to 5 V / 5 A example.

## Pinout (TO-263-5L, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `GND` | Ground reference; keep the feedback return clear of switching-current spikes. |
| 2 | `FB` | Output feedback from a resistor divider; regulates near 0.8 V. |
| 3 | `SW` | Internal switch output; connect to inductor and catch diode. |
| 4 | `EN` | High enables the regulator; low shuts it down. |
| 5 | `VIN` | 5–32 V supply input; bypass close to ground. |
| Metal tab | `SW` | Electrically connected to the switching node, **not ground**. |

## Basic buck circuit

Connect the inductor from `SW` to the output. Connect a Schottky catch diode with its **cathode at SW** and **anode at ground**. Place the input capacitor from `VIN` to ground and the output capacitor from the regulated output to ground. A resistor divider from output to ground feeds `FB`.

For upper divider resistor `Rtop` (output to `FB`) and lower resistor `Rbottom` (`FB` to ground), the nominal output is `0.8 V × (1 + Rtop/Rbottom)`. Use XLSEMI's component-selection and layout guidance for the chosen input and load conditions. The example in the datasheet uses a 33 µH inductor and a 33 nF feed-forward capacitor for 24 V to 5 V at 5 A.

Keep the high-current input capacitor, switch, diode, and inductor loop short. The metal tab carries the switching waveform, so its copper area must be treated as `SW` when laying out a board or attaching a heatsink.
