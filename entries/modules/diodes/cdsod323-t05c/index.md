## Overview

The **CDSOD323-T05C** is a Bourns SOD-323 transient voltage suppressor for **one line**. The **C suffix means bidirectional**: it responds to positive and negative transients across its two terminals. Use it as a shunt from a signal line to a low-inductance reference, near the point where the transient enters the board.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Working peak voltage, $V_{WM}$ | 5 V | Both directions |
| Minimum breakdown, $V_{BR}$ | 6 V | 1 mA, 25 °C |
| Maximum clamping voltage | 9.8 V | 1 A, 25 °C |
| Typical clamping voltage | 18.3 V | 17 A, 8/20 µs pulse |
| Maximum leakage | 5 µA | At 5 V working peak voltage |
| Typical junction capacitance | 3 pF | 0 V, 1 MHz |
| Peak pulse power | 350 W | 8/20 µs pulse |

## Terminals and application

```pinout
ic
```

The package has **no cathode polarity band for the bidirectional version**. Either terminal can face the protected line; connect the other to ground or another chosen reference. Keep the path from connector to TVS and the return path short. Confirm that the signal's normal positive and negative excursions remain inside the **5 V working peak** range.

```text
External line ───────────── protected circuit
              │
         CDSOD323-T05C
              │
             GND
```

The 9.8 V figure is a maximum at **1 A**; the 18.3 V figure is a **typical** clamp at **17 A** for an 8/20 µs pulse. Neither is a fixed threshold for every transient.

## Common mistakes

- **Following the draft A/K labels.** Those imply a unidirectional diode; the T05C is bidirectional.
- **Assuming 5 V is the clamp voltage.** It is the working peak voltage, while breakdown and surge clamps occur higher.
- **Applying the 350 W pulse rating as continuous power.** It refers to a short 8/20 µs transient.

## Source

- [Bourns CDSOD323-TxxC series datasheet](https://www.bourns.com/docs/Product-Datasheets/CDSOD323-TxxC.pdf); T05C column and bidirectional notes.
