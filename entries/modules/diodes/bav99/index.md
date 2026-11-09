## Overview

The **BAV99** is a series pair of silicon switching diodes in **SOT-23**. The Diodes Incorporated datasheet gives a **75 V repetitive peak reverse-voltage rating**, **300 mA continuous forward-current rating**, and **4 ns maximum reverse-recovery time** under the specified test. It is a silicon switching diode, so expect a higher forward drop than a Schottky part at comparable current.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 75 V | Repetitive peak |
| Continuous reverse voltage | 75 V | Maximum continuous blocking voltage |
| Continuous forward current, $I_F$ | 300 mA | At specified mounting and thermal conditions |
| Maximum forward voltage, $V_F$ | 0.855 V | At $I_F = 10$ mA, 25 °C |
| Maximum reverse-recovery time, $t_{rr}$ | 4 ns | IF = IR = 10 mA, recovery endpoint 10% of reverse current, 100 Ω load |
| Maximum reverse leakage | 2.5 µA at 75 V and 25 °C | Manufacturer test |
| Package power dissipation | 350 mW | Mounted on PCB with 1 in × 1 in, 2 oz copper pad; shared package |

## Polarity and pinout

```pinout
ic
```

The **SOT-23 top-view schematic** places **pin 1 at the first anode, pin 3 at the shared series junction, and pin 2 at the second cathode**. BAV99 is not a common-cathode pair.

## Typical connection

```text
pin 1 (A1) ──|>|── pin 3 (K1/A2) ──|>|── pin 2 (K2)
```

The junction at pin 3 lets the two diodes be used separately, or pins 1 and 2 can carry current through both in series. The 350 mW power limit is shared by the package, so check total dissipation from both junctions.

## Design notes

- Reverse-recovery time is tied to its measurement waveform and does not directly specify switching loss in every circuit.
- Forward-voltage and leakage limits are measured at stated currents and temperatures; check the curves or additional tables for other operating points.
- Apply the manufacturer’s thermal conditions before using the current or power ratings.

## Common mistakes

- **Using the peak reverse-voltage figure as an unrestricted DC rating.** For BAV99, the datasheet lists 75 V for continuous reverse blocking.
- **Ignoring pin order.** The SOT-23 series junction is pin 3, not a common cathode.
- **Treating package power as a per-diode allowance.** Both internal diodes share the package’s 350 mW limit.

## Source

- [Diodes Incorporated BAV99 datasheet](https://www.diodes.com/datasheet/download/BAV99.pdf); values are manufacturer-specific and conditional. Check another vendor’s version separately.
