## Overview

The **MBR1045** is a **single Schottky power rectifier** in TO-220AC. The cited Vishay General Semiconductor datasheet specifies **45 V repetitive peak reverse voltage** and **10 A average forward current** under the stated thermal setup. Use it for power rectification, freewheeling, or polarity protection after checking both voltage margin and heat removal.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 45 V | Maximum repetitive reverse peak |
| Average forward current, $I_{F(AV)}$ | 10 A | case temperature 25 °C; derate with case temperature |
| Maximum forward voltage, $V_F$ | 0.84 V | $I_F = 20$ A, at 25 °C junction temperature, 300 µs pulse |
| Non-repetitive peak forward surge, $I_{FSM}$ | 150 A | 8.3 ms single half-sine wave |
| Maximum reverse leakage | 0.10 mA at 45 V and 25 °C junction temperature | Manufacturer test condition |

## Polarity and pinout

```pinout
ic
```

For Vishay’s **TO-220AC MBR1045**, **pin 1 and the case/tab are cathode; pin 2 is anode**. The tab is electrically live and must be insulated from a heatsink that cannot be tied to the cathode.

## Typical connection

```text
Source ── pin 2 (A) |>| pin 1 / tab (K) ── load
```

Use a heatsink or copper area sized from the case-to-junction thermal path. Verify tab potential before mounting multiple devices on one heatsink.

## Design notes

- Average current and instantaneous forward-voltage test current are different. Do not treat a forward-voltage number measured at 20 A as the voltage at every load current.
- Estimate conduction loss from the actual $I_F$ and $V_F$ curve, then check junction temperature with the package’s thermal path.
- Reverse leakage rises with temperature, particularly for Schottky rectifiers; use the hot data where standby loss matters.
- The 150 A figure is a **non-repetitive** test event, not a continuous-current allowance.

## Common mistakes

- **Using the average-current headline without thermal derating.** The rating depends on the lead, case, or PCB conditions listed above.
- **Reversing the diode.** Check anode, cathode, and any live mounting tab before powering the circuit.
- **Using the surge number for repeated pulses.** Repetitive current must satisfy both electrical and thermal limits.

## Source

- [Vishay General Semiconductor MBR1045 datasheet](https://www.vishay.com/docs/88669/mbr10xx.pdf); these values apply to the stated manufacturer and variant. Check other manufacturers and suffixes separately.
