## Overview

The **BAT85** is an axial **Schottky barrier diode** in DO-34 (SOD68). It has a 30 V reverse-voltage rating and 200 mA average forward current rating under the cited thermal conditions. Low forward voltage makes it useful for small-signal detection, steering, or current-limited clamping.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Reverse voltage, $V_R$ | 30 V | Maximum rated reverse voltage |
| Average forward current, $I_F$ | 200 mA | At δ ≤ 0.5, 20 kHz half-sine waveform, 4 mm leads and PCB mounting |
| Maximum forward voltage, $V_F$ | 0.40 V | At $I_F = 10$ mA, 25 °C |
| Maximum reverse leakage, $I_R$ | 2 µA | At $V_R = 25$ V, 25 °C |
| Non-repetitive forward surge | 5 A for a pulse up to 10 ms, initial junction 25 °C | Do not use as a continuous rating |

## Polarity and pinout

```pinout
ic
```

The **banded axial lead is the cathode**. The other lead is the anode.

## Typical connection

```text
Signal/source ── A |>| K ── destination
```

The diode conducts from anode to cathode. In a clamp, limit current through the diode and verify the receiving rail or node can absorb that current.

## Design notes

- Forward voltage depends on current and temperature. The 0.40 V value is specified at 10 mA and does not describe every operating point.
- Reverse leakage increases with temperature; check the hot curve or limit when leakage matters to a detector or clamp.
- The current and surge figures have distinct thermal and time conditions. Size the part for actual waveform, board or lead cooling, and repetition rate.
- Nexperia currently lists this BAT85 variant as end of life; check availability and the chosen replacement’s package and ratings before a new design.

## Common mistakes

- **Reversing the anode and cathode.** That blocks the intended forward path or clamps the wrong polarity.
- **Treating the surge rating as continuous.** A short pulse allowance cannot be used as steady current.
- **Assuming the low-current forward voltage holds at maximum current.** Use the current-specific forward characteristic.

## Source

- [Nexperia BAT85 datasheet](https://assets.nexperia.com/documents/data-sheet/BAT85.pdf); values shown are tied to this manufacturer and its test conditions. Check other vendors separately.
