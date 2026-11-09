## Overview

The **D5V0H1B2LP** is a **single-line bidirectional** ESD protection diode from Diodes Incorporated in a compact X1-DFN1006-2 package. Put it across the exposed line and a low-inductance return to divert transient current before it reaches the protected circuit. Because it is bidirectional, either terminal can face the signal.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Maximum reverse standoff | 5.5 V | Normal line voltage |
| Breakdown voltage | 6–9 V | 1 mA, 25 °C |
| Maximum clamping voltage | 9 V | 1 A, 8/20 µs surge |
| Maximum clamping voltage | 12.5 V | 30 A, 8/20 µs surge |
| Leakage current | 200 nA max at 5 V | 25 °C |
| Capacitance | 85 pF typ | 0 V, 1 MHz, 25 °C |
| Additional rating | 375 W, 8/20 µs | See manufacturer test conditions |

## Terminals and application

```pinout
ic
```

The complete device is **bidirectional**; the earlier draft's anode/cathode labels did not describe its external behavior. Connect one terminal to the signal and the other to ground or the intended reference. Place the package near the connector and keep both the signal branch and transient return short.

```text
Exposed signal ───────────── protected input
               │
             D5V0H1B2LP
               │
              GND
```

The **5.5 V** value is its standoff rating, not its clamping voltage. The **12.5 V** maximum is measured at **30 A** with an **8/20 µs** waveform; a different surge can produce a different voltage. The 85 pF typical zero-bias capacitance must fit the protected interface's signal budget.

## Common mistakes

- **Using the draft A/K polarity labels.** Either orientation is valid for this bidirectional device.
- **Expecting a 5.5 V clamp.** Its breakdown and surge clamping voltages are higher than standoff.
- **Ignoring the ground path.** Long return traces add voltage during a fast ESD current pulse.

## Source

- [Diodes Incorporated D5V0H1B2LP datasheet](https://www.diodes.com/datasheet/download/D5V0H1B2LP.pdf).
