## Overview

This entry documents AiT’s **MBR2045CT**, which is a **dual common-cathode Schottky rectifier** in TO-220. The cited AiT Semiconductor datasheet specifies **45 V repetitive peak reverse voltage** and **20 A average forward current** under the stated thermal setup. Use it for power rectification, freewheeling, or polarity protection after checking both voltage margin and heat removal.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 45 V | Maximum repetitive reverse peak |
| Average forward current, $I_{F(AV)}$ | 20 A | 10 A per leg, 20 A total; apply case thermal limits |
| Maximum forward voltage, $V_F$ | 0.65 V | $I_F = 10$ A, at 25 °C ambient, per leg, pulsed test |
| Non-repetitive peak forward surge, $I_{FSM}$ | 250 A | 8.3 ms single half-sine wave |
| Maximum reverse leakage | 40 µA at 45 V and 25 °C ambient | Manufacturer test condition |

## Polarity and pinout

```pinout
ic
```

AiT’s **MBR2045CT** is a **dual common-cathode** device: pins **1 and 3 are anodes**, and **pin 2 is the shared cathode**. Check the case connection in the exact package drawing before heatsink mounting. The unsuffixed “MBR2045” stem can refer to different devices from other makers.

## Typical connection

```text
Input A ── pin 1 (A1) ──|>|──┐
                              ├── pin 2 (common K) ── output
Input B ── pin 3 (A2) ──|>|──┘
```

The two legs can rectify separate sources into one positive output. The 20 A headline is **total**; each leg has a 10 A average-current rating. Add both legs’ losses when sizing the heatsink.

## Design notes

- Average current and instantaneous forward-voltage test current are different. Do not treat a forward-voltage number measured at 10 A as the voltage at every load current.
- Estimate conduction loss from the actual $I_F$ and $V_F$ curve, then check junction temperature with the package’s thermal path.
- Reverse leakage rises with temperature, particularly for Schottky rectifiers; use the hot data where standby loss matters.
- The 250 A figure is a **non-repetitive** test event, not a continuous-current allowance.

## Common mistakes

- **Using the average-current headline without thermal derating.** The rating depends on the lead, case, or PCB conditions listed above.
- **Reversing the diode.** Check anode, cathode, and any live mounting tab before powering the circuit.
- **Using the surge number for repeated pulses.** Repetitive current must satisfy both electrical and thermal limits.

## Source

- [AiT Semiconductor MBR2045CT datasheet](https://ait-ic.com/wp-content/uploads/2025/10/MBR2045MBR20200CT_CTF_CS_CD_V10.pdf); these values apply to the stated manufacturer and variant. Check other manufacturers and suffixes separately.
