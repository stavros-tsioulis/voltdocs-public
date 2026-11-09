## Overview

The **MBR0520L** is a **Schottky rectifier** in SOD-123. The cited onsemi / Fairchild datasheet specifies **20 V repetitive peak reverse voltage** and **0.5 A average forward current** under the stated thermal setup. Use it for power rectification, freewheeling, or polarity protection after checking both voltage margin and heat removal.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 20 V | Maximum repetitive reverse peak |
| Average forward current, $I_{F(AV)}$ | 0.5 A | average rectified forward current; apply PCB thermal limits |
| Maximum forward voltage, $V_F$ | 0.385 V | $I_F = 0.5$ A, at 25 °C ambient |
| Non-repetitive peak forward surge, $I_{FSM}$ | 5.5 A | non-repetitive half-wave at 60 Hz |
| Maximum reverse leakage | 250 µA at 20 V and 25 °C | Manufacturer test condition |

## Polarity and pinout

```pinout
ic
```

The **cathode is the marked end** of the SOD-123 package. The onsemi package outline identifies pin 1 as cathode and pin 2 as anode.

## Typical connection

```text
Supply ── A |>| K ── low-current load
```

For reverse-polarity protection, place it in series with the supply and check the load’s lowest allowed input voltage after the diode drop. For freewheeling, orient the cathode toward the positive supply and the anode toward the switched load node.

## Design notes

- Average current and instantaneous forward-voltage test current are different. Do not treat a forward-voltage number measured at 0.5 A as the voltage at every load current.
- Estimate conduction loss from the actual $I_F$ and $V_F$ curve, then check junction temperature with the package’s thermal path.
- Reverse leakage rises with temperature, particularly for Schottky rectifiers; use the hot data where standby loss matters.
- The 5.5 A figure is a **non-repetitive** test event, not a continuous-current allowance.

## Common mistakes

- **Using the average-current headline without thermal derating.** The rating depends on the lead, case, or PCB conditions listed above.
- **Reversing the diode.** Check anode, cathode, and any live mounting tab before powering the circuit.
- **Using the surge number for repeated pulses.** Repetitive current must satisfy both electrical and thermal limits.

## Source

- [onsemi / Fairchild MBR0520L datasheet](https://www.onsemi.com/pdf/datasheet/mbr0520l-d.pdf); these values apply to the stated manufacturer and variant. Check other manufacturers and suffixes separately.
