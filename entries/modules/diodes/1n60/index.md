## Overview

The **1N60** is a **gold-bonded germanium diode** used for signal detection and low-current rectification. The ratings below describe **Central Semiconductor’s DO-7 version**. This older part number has been used by several manufacturers; compare the actual supplier’s datasheet before relying on these limits.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Peak repetitive reverse voltage | 100 V max | Central catalog rating |
| Average forward current | 50 mA max | Central catalog rating |
| Forward voltage | 1.0 V max | 5 mA, 25 °C |
| Package | DO-7 axial glass | Check device body and lead spacing |

## Polarity and detector connection

```pinout
ic
```

The pinout uses **A** and **K** as *functional lead names* rather than physical footprint numbers. Identify the cathode from the actual manufacturer marking before soldering. A detector commonly places the anode toward the incoming RF signal and the cathode toward the rectified output, then uses a load and capacitor to recover the envelope.

```text
RF source ── A |>| K ── detected output ── load/filter to ground
```

The Central catalog lists this as a gold-bonded germanium diode rather than a point-contact diode. That construction can be useful in detector and small-current rectifier circuits, but the catalog does not specify a universal forward drop at detector microamp currents. Germanium reverse leakage can matter in a high-impedance detector, especially as temperature rises. Measure or source-match parts when detector sensitivity or leakage is critical. A 1.0 V maximum forward-voltage specification at a stated current does **not** mean the diode needs 1.0 V before any signal is detected.

## Common mistakes

- **Assuming the number alone fixes all ratings.** Do not silently substitute a 1N60P or a part from another maker; construction and limits must be checked against that supplier’s sheet.
- **Using the part as a power rectifier.** The average current limit is only 50 mA.
- **Treating a forward-voltage limit as a fixed turn-on threshold.** The actual voltage depends on current and temperature.

## Source

- [Central Semiconductor germanium diode catalog](https://central.aeminc.com/datasheets/LSSGP106.PDF). Values in this entry are scoped to Central’s part.
