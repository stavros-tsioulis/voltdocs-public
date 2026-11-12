## Overview

The **LT8362** is an Analog Devices current-mode converter with an integrated 60 V, 2 A power switch. It accepts 2.8–60 V at `VIN` and can be configured as a boost, SEPIC, or inverting supply. Switching frequency is resistor-programmable from 300 kHz to 2 MHz. Burst Mode operation draws about 9 µA while sleeping between switch pulses; a `SYNC/MODE` pin also permits pulse-skipping, synchronization, and spread-spectrum modes.

The device comes in a **10-lead DFN** and a **16-position MSOP with four lead positions removed**. The 60 V switch rating is not a universal regulated-output rating: the allowed input/output combination depends on topology and the peak voltage at `SW`. See the [Analog Devices LT8362 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/lt8362.pdf) for design examples and limits.

## Pinouts (top view)

| Function | DFN pin | MSOP pin | Connection |
|---|---:|---:|---|
| `EN/UVLO` | 1 | 1 | Enable and programmable undervoltage-lockout input. |
| `VIN` | 2 | 3 | Input supply; bypass close to the ground pad. |
| `INTVCC` | 3 | 5 | Internal 3.2 V supply; bypass with 1 µF; do not load externally. |
| `BIAS` | 4 | 7 | Optional internal-regulator supply; ground if unused. |
| `VC` | 5 | 8 | Error-amplifier output for external compensation. |
| `FBX` | 6 | 9 | Feedback input for positive or negative outputs. |
| `RT` | 7 | 10 | Frequency-setting resistor to ground. |
| `SS` | 8 | 11 | Soft-start capacitor to ground. |
| `SYNC/MODE` | 9 | 12 | Mode selection or external synchronization clock. |
| `SW` | 10 | 16 (`SW1`), 14 (`SW2`) | Internal power-switch output; join the two MSOP pins. |
| `NC` | — | 6 | No internal connection; leave open. |
| Exposed ground pad | 11 | 17 | Solder to a continuous ground plane. |

The MSOP has **no leads at positions 2, 4, 13, and 15**. These are missing positions, not pins to wire. E- and I-grade parts are specified to 125 °C junction temperature; H-grade parts are specified to 150 °C.

## Basic design connections

Place the `VIN` bypass capacitor very close to the supply and ground pad. Put a 1 µF low-ESR ceramic capacitor from `INTVCC` to ground. Choose the inductor, diode, output capacitor, and feedback divider for the selected boost, SEPIC, or inverting topology using the datasheet examples. Route `FBX`, `RT`, `SS`, and `VC` to quiet ground copper near their pins, and keep the `SW` copper small.

`EN/UVLO` can be driven directly or from an input divider for undervoltage lockout. If `BIAS` is unused, tie it to ground. `SYNC/MODE` grounded selects Burst Mode; left open selects pulse-skipping; a 100 kΩ resistor to ground enables Burst Mode with spread spectrum. Other modes are detailed in the datasheet.
