## Overview

The **1N5399** is a **standard silicon rectifier** in DO-41 (DO-204AL) axial. The cited Vishay General Semiconductor datasheet specifies **1000 V repetitive peak reverse voltage** and **1.5 A average forward current** under the stated thermal setup. Use it for power rectification, freewheeling, or polarity protection after checking both voltage margin and heat removal.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 1000 V | Maximum repetitive reverse peak |
| Average forward current, $I_{F(AV)}$ | 1.5 A | 12.7 mm lead length at lead temperature 70 °C |
| Maximum forward voltage, $V_F$ | 1.4 V | $I_F = 1.5$ A, at 70 °C ambient |
| Non-repetitive peak forward surge, $I_{FSM}$ | 50 A | 8.3 ms single half-sine wave |
| Maximum reverse leakage | 5 µA at 1000 V and 25 °C | Manufacturer test condition |

## Polarity and pinout

```pinout
ic
```

The **color band marks the cathode**. The opposite axial lead is the anode. The functional pin IDs do not dictate a PCB footprint numbering standard.

## Typical connection

```text
AC or pulsed source ── A |>| K ── filter/load
```

This is a standard-recovery diode. For high-frequency switching, compare its typical 2 µs recovery time with the circuit’s switching period and loss budget. The 1000 V rating is the same as a 1N4007; its 1.5 A current rating is the higher headline value.

## Design notes

- Average current and instantaneous forward-voltage test current are different. Do not treat a forward-voltage number measured at 1.5 A as the voltage at every load current.
- Estimate conduction loss from the actual $I_F$ and $V_F$ curve, then check junction temperature with the package’s thermal path.
- Reverse leakage rises with temperature, particularly for Schottky rectifiers; use the hot data where standby loss matters.
- The 50 A figure is a **non-repetitive** test event, not a continuous-current allowance.

## Common mistakes

- **Using the average-current headline without thermal derating.** The rating depends on the lead, case, or PCB conditions listed above.
- **Reversing the diode.** Check anode, cathode, and any live mounting tab before powering the circuit.
- **Using the surge number for repeated pulses.** Repetitive current must satisfy both electrical and thermal limits.

## Source

- [Vishay General Semiconductor 1N5399 datasheet](https://www.vishay.com/docs/88514/1n5391.pdf); these values apply to the stated manufacturer and variant. Check other manufacturers and suffixes separately.
