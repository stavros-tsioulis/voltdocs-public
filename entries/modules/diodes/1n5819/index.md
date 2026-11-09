## Overview

The **1N5819** is an axial-lead Schottky barrier rectifier. It is rated for **40 V peak repetitive reverse voltage** and **1 A average rectified forward current** under the onsemi datasheet test conditions. Its low forward drop and majority-carrier behavior make it useful as a low-voltage supply rectifier, a freewheel path, or series polarity protection.

The current rating depends on heat removal through the leads and mounting. In particular, the datasheet specifies 1 A with cathode-lead temperature at 90 °C and the stated PCB mounting and reverse-voltage conditions; a hot or poorly cooled assembly may require less current.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Peak repetitive reverse voltage, $V_{RRM}$ | 40 V | Also DC blocking voltage |
| RMS reverse voltage, $V_{R(RMS)}$ | 28 V | Datasheet rating |
| Non-repetitive peak reverse voltage, $V_{RSM}$ | 48 V | Datasheet rating |
| Average rectified forward current, $I_O$ | 1 A | Cathode-lead temperature 90 °C; see datasheet mounting conditions |
| One-cycle forward surge current, $I_{FSM}$ | 25 A | Non-repetitive 60 Hz half-wave surge |
| Maximum forward voltage, $V_F$ | 0.600 V | Pulsed $I_F = 1$ A, lead temperature 25 °C |
| Maximum reverse current, $I_R$ | 1 mA | Rated DC reverse voltage, lead temperature 25 °C |
| Junction temperature with reverse voltage applied | −65 to +125 °C | Operating and storage range |

## Polarity and pinout

```pinout
ic
```

| Lead | Function | Identification |
|---|---|---|
| Pin 1 | Cathode (`K`) | Banded end of the axial body |
| Pin 2 | Anode (`A`) | Unbanded end |

When forward biased, conventional current flows from anode to cathode. The polarity band marks the cathode. The onsemi package outline numbers the cathode as pin 1; the lead numbers are a documentation convention for an otherwise symmetric axial shape.

## Family comparison

| Part | Average forward current | Peak repetitive reverse voltage | Maximum $V_F$ at 1 A |
|---|---:|---:|---:|
| 1N5817 | 1 A | 20 V | 0.45 V |
| 1N5818 | 1 A | 30 V | 0.55 V |
| 1N5819 | 1 A | 40 V | 0.60 V |
| 1N5820 | 3 A | 20 V | 0.370 V |
| 1N5821 | 3 A | 30 V | 0.380 V |
| 1N5822 | 3 A | 40 V | 0.390 V |

These figures describe the onsemi variants at the stated tests. The 3 A parts use a larger axial package; do not assume the two families share a footprint.

## Typical connections

**Series polarity protection:** Place the anode toward the positive source and the banded cathode toward the load. This passes current with correct polarity and blocks a reversed supply. Include the diode's forward drop in the load voltage and power budget.

**Inductive freewheel path:** Place the cathode at the positive end of a DC coil or switched inductor and the anode at the low-side switch node. It is normally reverse biased, then conducts when the switch opens. For a switching converter, verify reverse voltage, peak current, heating, and switching waveform against the selected topology.

## Common mistakes

- **Confusing the two Schottky families.** The 1N5817–1N5819 parts are rated 1 A; the physically larger 1N5820–1N5822 parts are rated 3 A under their datasheet conditions.
- **Ignoring reverse leakage.** Schottky diodes can leak appreciable current in reverse bias, especially at higher temperature. Check this when using one as a battery isolation or blocking diode.
- **Using the surge rating continuously.** The 25 A value applies to one non-repetitive 60 Hz half-wave cycle, not normal load current.

## Notes

- Source: [onsemi 1N5819 family datasheet](https://www.onsemi.com/pdf/datasheet/1n5817-d.pdf). Check the exact manufacturer's datasheet and package before substitution.
- Both families specify a 150 °C peak operating junction temperature with forward current applied, while the reverse-voltage operating range in the ratings table ends at 125 °C.
