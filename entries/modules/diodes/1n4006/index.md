## Overview

The **1N4006** is a two-lead silicon rectifier in the 1N4001–1N4007 family. In onsemi's axial package it handles **1 A average rectified current** under the specified 60 Hz, resistive-load test at 75 °C ambient. This member's distinguishing rating is **800 V peak repetitive reverse voltage**; the higher-numbered family members have higher reverse-voltage ratings.

Use it for low-frequency rectification, series reverse-polarity protection, or a flyback path across a DC relay or solenoid coil. Choose the diode from the reverse voltage and current conditions of the actual circuit; the 1 A figure is tied to the datasheet's thermal and waveform conditions.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Peak repetitive reverse voltage, $V_{RRM}$ | 800 V | Also the DC blocking voltage |
| RMS reverse voltage, $V_{R(RMS)}$ | 560 V | Datasheet rating |
| Non-repetitive peak reverse voltage, $V_{RSM}$ | 1000 V | Single-phase, 60 Hz half-wave |
| Average rectified forward current, $I_O$ | 1 A | 60 Hz resistive load, $T_A = 75\,°C$ |
| One-cycle forward surge current, $I_{FSM}$ | 30 A | Non-repetitive surge at rated load |
| Instantaneous forward drop, $V_F$ | 1.1 V max | $I_F = 1$ A, $T_J = 25\,°C$ |
| Reverse current, $I_R$ | 10 µA max | Rated DC reverse voltage, $T_J = 25\,°C$ |
| Junction temperature | −65 to +150 °C | Operating and storage |

## Polarity and pinout

```pinout
ic
```

| Package lead | Function | Identification |
|---|---|---|
| Pin 1 | Cathode (`K`) | Lead nearest the polarity band |
| Pin 2 | Anode (`A`) | Lead at the unbanded end |

Conventional current flows from the anode to the cathode when the diode is forward biased. In reverse bias it blocks up to its specified voltage rating. The band identifies the **cathode**; the two axial leads are otherwise physically similar.

## 1N400x family comparison

| Part | Peak repetitive reverse voltage | RMS reverse voltage |
|---|---:|---:|
| 1N4001 | 50 V | 35 V |
| 1N4002 | 100 V | 70 V |
| 1N4003 | 200 V | 140 V |
| 1N4004 | 400 V | 280 V |
| 1N4005 | 600 V | 420 V |
| 1N4006 | 800 V | 560 V |
| 1N4007 | 1000 V | 700 V |

The current and forward-voltage limits above are shared across the family in the onsemi datasheet. The table is useful when substituting a higher-voltage family member, provided the package and manufacturer specifications also fit the design.

## Typical connections

**Series supply protection:** Connect the anode to a positive DC supply input and the cathode (banded end) to the protected load. The diode conducts with correct polarity and blocks a reversed supply. Allow for its forward drop and resulting heat.

**Relay coil flyback:** Connect the cathode to the coil's positive supply end and the anode to its switched, low-side end. The diode is reverse biased while the coil is energized and conducts when the switch opens, providing a path for coil current. This slows release of the relay; use another suppression method if release time matters.

## Common mistakes

- **Treating the band as the anode.** The band marks the cathode. Reversed placement in a flyback circuit can short the supply when the switch turns on.
- **Treating 30 A surge as continuous current.** It is a non-repetitive, one-cycle rating; continuous use must respect the average current and thermal conditions.
- **Using a standard recovery rectifier as a high-frequency switching diode.** The datasheet describes this family as standard recovery; select a diode specified for the switching frequency when reverse-recovery loss matters.

## Notes

- Ratings here are for the [onsemi 1N4001–1N4007 family datasheet](https://www.onsemi.com/pdf/datasheet/1n4001-d.pdf). Verify the chosen vendor's datasheet for a part from another manufacturer.
- In onsemi's ordering table the `G` suffixed versions remain listed, while the unsuffixed versions are marked discontinued. Check the exact orderable suffix when sourcing.
