## Overview

The **MUR410** is an onsemi **4 A ultrafast rectifier** in an axial case 267 package. Its repetitive peak reverse-voltage rating is **100 V**. It suits switching-supply rectification and freewheel paths when the voltage, current, recovery, and thermal limits match the circuit.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 100 V | Maximum repetitive reverse peak |
| Average rectified forward current, $I_{F(AV)}$ | 4 A | Square wave; ambient temperature 80 °C; datasheet mounting method #3 |
| Maximum forward voltage, $V_F$ | 0.88 V | $I_F = 3$ A, junction temperature 25 °C; pulsed test |
| Maximum reverse-recovery time, $t_{rr}$ | 25 ns | $I_F = 0.5$ A, reverse current 1 A, recovery endpoint 0.25 A |
| Non-repetitive forward surge current, $I_{FSM}$ | 125 A | Single half-wave at 60 Hz, superimposed on rated load |
| Maximum reverse current, $I_R$ | 0.005 mA | Rated DC reverse voltage, junction temperature 25 °C; pulsed test |

## Polarity and pinout

```pinout
ic
```

The **polarity band marks the cathode**. The other lead is the anode. Current flows from anode to cathode when forward biased. Pinout IDs indicate functional leads rather than a footprint numbering standard.

## Freewheel connection

```text
Positive supply ─────┬── inductive load ── switch ── ground
                     │                    │
                     └──── K |<| A ──────┘
                           MUR410
```

The diode is reverse biased while the switch conducts. When the switch opens, it provides a path for the inductive current. Check the peak reverse voltage when the switch is on, current during decay, and diode temperature at the switching frequency.

## Design notes

- The **4 A** average-current rating uses onsemi's mounting method #3 and 80 °C ambient condition. Use the datasheet thermal curves for the actual board and enclosure.
- The **25 ns** recovery figure is tied to its switching test. Reverse-recovery loss depends on the real current slew rate, voltage, and junction temperature.
- The **125 A** surge rating applies to a non-repetitive half-wave event; it does not raise the continuous current rating.
- Forward loss is approximately $I_F V_F$. The table's 0.88 V limit is measured at 3 A and 25 °C junction temperature; use the characteristic curves at other conditions.

## Common mistakes

- **Reversing the band.** The cathode must face the positive side in the shown freewheel circuit.
- **Treating surge current as continuous current.** Repeated high-current pulses require thermal and waveform checks.
- **Ignoring the mounting condition.** A 4 A headline rating does not mean 4 A is safe on every layout or at every ambient temperature.

## Source

- [onsemi MUR405–MUR460 datasheet](https://www.onsemi.com/pdf/datasheet/mur420-d.pdf); the figures above apply to the onsemi variant and stated test conditions. Check another vendor's version separately.
