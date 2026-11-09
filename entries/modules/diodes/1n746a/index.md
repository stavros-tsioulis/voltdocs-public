## Overview

The **1N746A** is a **3.3 V nominal Zener diode** in a DO-35 glass axial package. Good-Ark specifies **3.14–3.47 V at 20 mA test current** and a **500 mW** power limit when the lead-temperature condition is met. Use it for a current-limited shunt reference or simple clamp where its voltage tolerance and thermal drift are acceptable.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Nominal Zener voltage, $V_Z$ | 3.3 V | At $I_Z = 20$ mA |
| Specified Zener voltage range | 3.14–3.47 V | At $I_Z = 20$ mA; 25 °C ambient |
| Maximum Zener impedance, $Z_{ZT}$ | 28 Ω | At $I_Z = 20$ mA |
| Maximum reverse leakage | 10 µA | At $V_R = 1$ V, 25 °C ambient |
| Maximum Zener current, $I_{ZM}$ | 110 mA | Datasheet part table; apply thermal derating |
| Power dissipation limit | 500 mW | Lead temperature 75 °C; leads 9.5 mm from case held at ambient temperature |

## Polarity and pinout

```pinout
ic
```

The **banded lead is the cathode**. In a positive-voltage shunt reference, the cathode faces the positive node and the anode faces ground. Forward bias gives an ordinary diode drop rather than the 3.3 V Zener voltage.

## Basic shunt connection

```text
Supply ── current-limiting R ──┬── reference / load
                              │
                            K │ 1N746A
                            A │
Ground ────────────────────────┴── return
```

The resistor current is approximately $(V_{IN}-V_Z)/R$; the Zener carries that current less the load current. Check minimum supply and maximum load for enough current, then maximum supply and minimum load for $P_Z ≈ V_Z I_Z$. Stay below the derated power and 110 mA Zener-current limits.

## Design notes

- The 3.14–3.47 V range and 28 Ω impedance are specified at **20 mA**. A lightly biased diode may sit at a different voltage.
- The 500 mW rating depends on lead temperature and heat removal; a hot enclosure or short copper pads can reduce available dissipation.
- For specified transient energy or ESD protection, use a part with a matching pulse rating rather than treating this steady-state Zener as a TVS diode.

## Common mistakes

- **Leaving out the series resistor.** A low-impedance supply can exceed the diode’s current and power limits.
- **Reversing the band.** Forward bias does not provide the stated Zener voltage.
- **Treating 3.3 V as exact at every current.** The table range is measured at 20 mA and 25 °C ambient.

## Source

- [Good-Ark 1N746A–1N759A datasheet](https://goodarksemi.com/docs/datasheets/zener_diodes/1N7xxA.pdf); the values above apply to Good-Ark’s part and test setup. Verify other makers separately.
