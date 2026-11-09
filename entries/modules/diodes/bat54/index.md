## Overview

The **BAT54** is a single **SOT-23 Schottky barrier diode**. It is rated for 30 V reverse voltage and 200 mA average rectified output current with the specified FR-4 mounting condition. Its small size and low forward drop suit signal steering and low-current clamps.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Reverse voltage, $V_R$ | 30 V | Maximum rated reverse voltage |
| Average rectified output current, $I_F$ | 200 mA | See package and temperature conditions in source datasheet |
| Maximum forward voltage, $V_F$ | 0.40 V | At $I_F = 10$ mA, 25 °C |
| Maximum reverse leakage, $I_R$ | 2 µA | At $V_R = 25$ V, 25 °C |
| Non-repetitive forward surge | 600 mA for a pulse shorter than 1 s | Do not use as a continuous rating |
| Package power dissipation | 200 mW | Mounted on FR-4 using the recommended pad layout |

## Polarity and pinout

```pinout
ic
```

In the manufacturer’s **top-view SOT-23** diagram, **pin 1 is anode, pin 2 is not connected, and pin 3 is cathode**. The package is not an axial-band part.

## Typical connection

```text
pin 1 (A) ──|>|── pin 3 (K)       pin 2: NC
```

For a signal clamp, add a resistor or another current-limiting element and verify the connected rail can absorb the diverted current. The diode is not a drop-in replacement for a 1 A power rectifier.

## Design notes

- Forward voltage depends on current and temperature. The 0.40 V value is specified at 10 mA and does not describe every operating point.
- Reverse leakage increases with temperature; check the hot curve or limit when leakage matters to a detector or clamp.
- The current and surge figures have distinct thermal and time conditions. Size the part for actual waveform, board or lead cooling, and repetition rate.

## Common mistakes

- **Reversing the anode and cathode.** That blocks the intended forward path or clamps the wrong polarity.
- **Treating the surge rating as continuous.** A short pulse allowance cannot be used as steady current.
- **Assuming the low-current forward voltage holds at maximum current.** Use the current-specific forward characteristic.

## Source

- [Diodes Incorporated BAT54 datasheet](https://www.diodes.com/datasheet/download/BAT54S.pdf); values shown are tied to this manufacturer and its test conditions. Check other vendors separately.
