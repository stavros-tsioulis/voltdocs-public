## Overview

The **LT3743** is a fixed-frequency synchronous step-down **LED controller** for a **6–36 V input**. It drives external high-side and low-side power MOSFETs, senses inductor/LED current through an external resistor, and switches external output capacitors for rapid changes between two regulated LED-current levels. Analog Devices shows a **20 A LED application**; that current is determined by the complete circuit and its thermal design, not by an integrated 20 A output stage. This page's pin numbers describe the **UFD 28-lead QFN**. The FE TSSOP variant uses different numbers.

## QFN-28 pinout

| Lead(s) | Signal | Function |
|---|---|---|
| 1, 5, 9, 20, 21, exposed 29 | `GND` | Ground; solder the underside pad to PCB copper |
| 2 | `EN/UVLO` | Enable and programmable undervoltage lockout |
| 3 | `VREF` | Buffered 2 V reference output |
| 4 | `CTRL_T` | Thermal current-reduction control |
| 6, 7 | `CTRL_H`, `CTRL_L` | High and low regulated-current setpoints |
| 8 | `SS` | Soft-start capacitor |
| 10 | `FB` | Output-voltage feedback and open-LED overvoltage protection |
| 11, 12 | `SENSE+`, `SENSE-` | Kelvin connections to the external current-sense resistor |
| 13, 14 | `VCL`, `VCH` | Compensation for low and high current loops |
| 15, 16 | `RT`, `SYNC` | Frequency-setting resistor and optional external clock |
| 17, 18 | `CTRL_SEL`, `PWM` | Current-level selection and PWM dimming inputs |
| 19, 22 | `PWMGH`, `PWMGL` | Gate drives for external load-capacitor switching MOSFETs |
| 23, 26 | `HG`, `LG` | High-side and low-side power-MOSFET gate drives |
| 24, 25 | `SW`, `CBOOT` | Switch node and bootstrap supply |
| 27 | `VCC_INT` | Regulated internal 5 V and gate-drive supply output |
| 28 | `VIN` | Input supply; bypass locally |

## Current control and external parts

Set the switching frequency from **200 kHz to 1 MHz** with a resistor from RT to ground. Ground SYNC when synchronization is unused. `CTRL_H` sets the high LED-current level and overcurrent point; `CTRL_L` sets the low level, while `CTRL_SEL` switches between them. `CTRL_T` can reduce both levels as temperature rises. Pull PWM to VCC_INT if PWM dimming is unused.

The LT3743 regulates current through the voltage across an **external sense resistor**. Follow the datasheet's control-voltage and sense-resistor equations for the chosen operating point; the current is not fixed at 20 A or at one universal 50 mV threshold. Route SENSE+ and SENSE− directly to the resistor terminals. The two PWM gate outputs control external switches that connect the appropriate output capacitors to the LED load; they are distinct from the main HG/LG switching MOSFET gates.

Bypass VIN close to the package, connect VCC_INT and the CBOOT diode/capacitor network as specified, and solder exposed pad 29 to ground copper. See the [LT3743 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/3743fe.pdf) for the application circuits, compensation values, and FE package pin map.
