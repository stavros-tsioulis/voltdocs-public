## Overview

The **BAT54S** contains **two series-connected Schottky diodes** in one SOT-23 package. The shared midpoint is pin 3. Each diode is subject to the family’s 30 V reverse rating, and total heating must stay within the **shared 200 mW package limit** under the specified board condition.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Reverse voltage, $V_R$ | 30 V | Maximum rated reverse voltage |
| Average rectified output current, $I_F$ | 200 mA | See package and temperature conditions in source datasheet |
| Maximum forward voltage, $V_F$ | 0.40 V | At $I_F = 10$ mA, 25 °C |
| Maximum reverse leakage, $I_R$ | 2 µA | At $V_R = 25$ V, 25 °C |
| Non-repetitive forward surge | 600 mA for a pulse shorter than 1 s | Do not use as a continuous rating |
| Package power dissipation | 200 mW | Shared package limit on FR-4 with recommended pad layout |

## Polarity and pinout

```pinout
ic
```

In the manufacturer’s **top-view SOT-23** diagram, **pin 1 is the first anode, pin 3 joins the first cathode to the second anode, and pin 2 is the second cathode**. BAT54S is a **series pair**; BAT54C is the common-cathode pair.

## Typical connection

```text
pin 1 (A1) ──|>|── pin 3 (K1 / A2) ──|>|── pin 2 (K2)
```

Use pin 3 when the midpoint is needed. The two external ends alone behave as two forward drops in series. This is not a common-cathode steering pair, and it does not by itself provide a bidirectional clamp to a GPIO. For rail clamps, check signal levels, rail behavior, current limiting, and the actual diode orientation.

## Design notes

- Forward voltage depends on current and temperature. The 0.40 V value is specified at 10 mA and does not describe every operating point.
- Reverse leakage increases with temperature; check the hot curve or limit when leakage matters to a detector or clamp.
- The current and surge figures have distinct thermal and time conditions. Size the part for actual waveform, board or lead cooling, and repetition rate.

## Common mistakes

- **Reversing the anode and cathode.** That blocks the intended forward path or clamps the wrong polarity.
- **Treating the surge rating as continuous.** A short pulse allowance cannot be used as steady current.
- **Assuming the low-current forward voltage holds at maximum current.** Use the current-specific forward characteristic.

## Source

- [Diodes Incorporated BAT54S datasheet](https://www.diodes.com/datasheet/download/BAT54S.pdf); values shown are tied to this manufacturer and its test conditions. Check other vendors separately.
