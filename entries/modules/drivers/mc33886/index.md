## Overview

The **MC33886** is a 5 A H-bridge driver for brushed DC motors and other bidirectional inductive loads. It integrates MOSFET output stages, a charge pump, two logic inputs, two disable inputs, and an active-low open-drain fault output. The datasheet specifies operation from **5 V to 28 V** across its stated parametric conditions; operation up to **40 V** requires the derating described in the datasheet.

## Quick reference

| | |
|---|---|
| **Package** | 20-pin HSOP with exposed thermal pad |
| **Output current** | Up to 5 A continuous, subject to thermal design |
| **PWM frequency** | Up to 10 kHz |
| **Supply** | 5–28 V specified; up to 40 V with derating |
| **Disable controls** | `D1` high or `D2` low places both outputs in high impedance |
| **Fault indication** | `FS`, active-low open-drain output; requires a pull-up |

## Pinout (HSOP-20, top view)

```
         ┌───────────────┐
  AGND ──│ 1          20 │── DNC
    FS ──│ 2          19 │── IN2
   IN1 ──│ 3          18 │── D1
    V+ ──│ 4          17 │── CCP
    V+ ──│ 5          16 │── V+
  OUT1 ──│ 6          15 │── OUT2
  OUT1 ──│ 7          14 │── OUT2
   DNC ──│ 8          13 │── D2
  PGND ──│ 9          12 │── PGND
  PGND ──│ 10         11 │── PGND
         └───────────────┘
```

| Pin | Name | Function |
|---|---|---|
| 1 | `AGND` | Low-current analog ground |
| 2 | `FS` | Active-low open-drain fault status; pull up to 5 V |
| 3 | `IN1` | Logic input controlling OUT1 |
| 4, 5, 16 | `V+` | Positive motor and bridge supply connections |
| 6, 7 | `OUT1` | First H-bridge output; connect both pins |
| 8, 20 | `DNC` | Manufacturing test pins; leave open or connect to ground as directed by the datasheet |
| 9–12 | `PGND` | High-current bridge ground connections |
| 13 | `D2` | Active-low disable input; low makes both outputs high impedance |
| 14, 15 | `OUT2` | Second H-bridge output; connect both pins |
| 17 | `CCP` | Charge-pump filter capacitor connection |
| 18 | `D1` | Active-high disable input; high makes both outputs high impedance |
| 19 | `IN2` | Logic input controlling OUT2 |

## Control

With `D1` low and `D2` high, each `IN` pin controls its matching `OUT` pin. Opposite input states drive the motor in one direction or the other. Equal input states drive both motor terminals to the same rail for braking. Setting `D1` high or `D2` low disables both output stages.

A capacitor of up to 33 nF from `CCP` to `PGND` reduces charge-pump noise and helps the device achieve its maximum switching performance. NXP states that the driver can operate without this capacitor.

[Source: NXP MC33886 datasheet](https://www.nxp.com/docs/en/data-sheet/MC33886.pdf)
