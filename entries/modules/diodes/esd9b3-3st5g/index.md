## Overview

The **ESD9B3.3ST5G** is a **single-line bidirectional** ESD protection diode from onsemi in a compact SOD-923 package. Put it across the exposed line and a low-inductance return to divert transient current before it reaches the protected circuit. Because it is bidirectional, either terminal can face the signal.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Maximum reverse standoff | 3.3 V | Normal line voltage |
| Breakdown voltage | 5–7 V | 1 mA, 25 °C |
| Maximum clamping voltage | 10.5 V | 1 A, 8/20 µs surge |
| Maximum clamping voltage | 11.5 V | 2 A, 8/20 µs surge |
| Leakage current | 100 nA max at 3.3 V | 25 °C |
| Capacitance | 15 pF typ | 0 V, 1 MHz, 25 °C |
| Additional rating | ±18 kV IEC 61000-4-2 contact and air discharge | See manufacturer test conditions |

## Terminals and application

```pinout
ic
```

The complete device is **bidirectional**; the earlier draft's anode/cathode labels did not describe its external behavior. Connect one terminal to the signal and the other to ground or the intended reference. Place the package near the connector and keep both the signal branch and transient return short.

```text
Exposed signal ───────────── protected input
               │
             ESD9B3.3ST5G
               │
              GND
```

The **3.3 V** value is its standoff rating, not its clamping voltage. The **11.5 V** maximum is measured at **2 A** with an **8/20 µs** waveform; a different surge can produce a different voltage. The 15 pF typical zero-bias capacitance must fit the protected interface's signal budget.

## Common mistakes

- **Using the draft A/K polarity labels.** Either orientation is valid for this bidirectional device.
- **Expecting a 3.3 V clamp.** Its breakdown and surge clamping voltages are higher than standoff.
- **Ignoring the ground path.** Long return traces add voltage during a fast ESD current pulse.

## Source

- [onsemi ESD9B3.3ST5G datasheet](https://www.onsemi.com/pdf/datasheet/esd9b-d.pdf).
