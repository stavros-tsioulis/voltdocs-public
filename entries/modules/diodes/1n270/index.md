## Overview

The **1N270** is a **gold-bonded germanium diode** used for signal detection and low-current rectification. The ratings below describe **Central Semiconductor’s DO-7 version**. This older part number has been used by several manufacturers; compare the actual supplier’s datasheet before relying on these limits.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Peak repetitive reverse voltage | 80 V max | Central catalog rating |
| Average forward current | 100 mA max | Central catalog rating |
| Forward voltage | 1.0 V max | 200 mA test current, 25 °C |
| Package | DO-7 axial glass | Check device body and lead spacing |

## Polarity and detector connection

```pinout
ic
```

The pinout uses **A** and **K** as *functional lead names* rather than physical footprint numbers. Identify the cathode from the actual manufacturer marking before soldering. A detector commonly places the anode toward the incoming RF signal and the cathode toward the rectified output, then uses a load and capacitor to recover the envelope.

```text
RF source ── A |>| K ── detected output ── load/filter to ground
```

Central lists this as a gold-bonded DO-7 germanium diode with a 1.0 V maximum forward voltage at 200 mA. The current used for that voltage test is greater than its 100 mA average rectified limit, so it is a short test point, not a suggested continuous operating current. Germanium reverse leakage can matter in a high-impedance detector, especially as temperature rises. Measure or source-match parts when detector sensitivity or leakage is critical. A 1.0 V maximum forward-voltage specification at a stated current does **not** mean the diode needs 1.0 V before any signal is detected.

## Common mistakes

- **Assuming the number alone fixes all ratings.** Other manufacturers publish materially different 1N270 limits; do not treat Central’s 80 V/100 mA figures as universal.
- **Using the part as a power rectifier.** The average current limit is only 100 mA.
- **Treating a forward-voltage limit as a fixed turn-on threshold.** The actual voltage depends on current and temperature.

## Source

- [Central Semiconductor germanium diode catalog](https://central.aeminc.com/datasheets/LSSGP106.PDF). Values in this entry are scoped to Central’s part.
