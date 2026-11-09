## Overview

The **BAV21** is a single high-voltage switching diode in **DO-35 (DO-204AH)**. The Vishay Semiconductors datasheet gives a **250 V repetitive peak reverse-voltage rating**, **250 mA continuous forward-current rating**, and **50 ns maximum reverse-recovery time** under the specified test. It is a silicon switching diode, so expect a higher forward drop than a Schottky part at comparable current.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 250 V | Repetitive peak |
| Continuous reverse voltage | 200 V | Maximum continuous blocking voltage |
| Continuous forward current, $I_F$ | 250 mA | At specified mounting and thermal conditions |
| Maximum forward voltage, $V_F$ | 1 V | At $I_F = 100$ mA, 25 °C |
| Maximum reverse-recovery time, $t_{rr}$ | 50 ns | IF = IR = 30 mA, recovery endpoint 3 mA, 100 Ω load |
| Maximum reverse leakage | 100 nA at 200 V and 25 °C | Manufacturer test |
| Package power dissipation | 500 mW | 25 °C ambient; use datasheet derating |

## Polarity and pinout

```pinout
ic
```

The **black band identifies the cathode** of the axial package. The unbanded lead is the anode; pinout IDs indicate functional terminals.

## Typical connection

```text
Source ── A |>| K ── load
```

Use it for small-signal rectification or switching when its high reverse-voltage rating and recovery time fit the circuit. The 250 V peak repetitive rating differs from the 200 V continuous reverse-voltage rating.

## Design notes

- Reverse-recovery time is tied to its measurement waveform and does not directly specify switching loss in every circuit.
- Forward-voltage and leakage limits are measured at stated currents and temperatures; check the curves or additional tables for other operating points.
- Apply the manufacturer’s thermal conditions before using the current or power ratings.

## Common mistakes

- **Using the peak reverse-voltage figure as an unrestricted DC rating.** For BAV21, the datasheet lists 200 V for continuous reverse blocking.
- **Ignoring pin order.** The banded end is the cathode.
- **Treating package power as a per-diode allowance.** The 500 mW limit depends on actual heat removal.

## Source

- [Vishay Semiconductors BAV21 datasheet](https://www.vishay.com/docs/85543/bav17.pdf); values are manufacturer-specific and conditional. Check another vendor’s version separately.
