## Overview

The **BZX79C5V1** is a **5.1 V nominal Zener diode** in onsemi's axial case 017AG. Its specified Zener voltage is **4.8–5.4 V** at **5 mA test current**. It is suitable for a current-limited shunt reference or simple clamp; the voltage varies with current and temperature.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Nominal Zener voltage, $V_Z$ | 5.1 V | At $I_Z = 5$ mA |
| Zener voltage range | 4.8–5.4 V | At $I_Z = 5$ mA; junction in thermal equilibrium at 30 ±1 °C lead temperature; 3/8 in lead length |
| Maximum Zener impedance, $Z_Z$ | 60 Ω | At $I_Z = 5$ mA |
| Maximum reverse leakage, $I_R$ | 2 µA | At $V_R = 2$ V; 25 °C ambient |
| Power dissipation limit, $P_D$ | 500 mW | Lead temperature ≤75 °C; 3/8 in lead length; derate 4 mW/°C above 75 °C |
| Maximum forward voltage | 1.2 V | At $I_F = 200$ mA |

## Polarity and pinout

```pinout
ic
```

The **banded lead is the cathode**. Place it toward the positive node in a positive-voltage shunt circuit; the unbanded anode faces ground. The pinout IDs identify functional leads, not a footprint numbering standard.

## Basic shunt connection

```text
Supply ── current-limiting R ──┬── clamped node / load
                              │
                            K │ BZX79C5V1
                            A │
Ground ────────────────────────┴── return
```

The resistor limits current shared by the load and Zener. Estimate the resistor current as $(V_{IN} - V_Z)/R$ and subtract load current to obtain $I_Z$. Check for enough Zener current at minimum supply and maximum load, and check $P_Z ≈ V_Z I_Z$ at maximum supply and minimum load. Apply the lead-temperature derating to the 500 mW rating.

## Selection notes

- The 4.8–5.4 V range and 60 Ω impedance are specified at **5 mA**. Operation near the knee or leakage region can produce a different voltage.
- The 500 mW limit assumes the stated lead temperature and length; layout and ambient temperature affect available power.
- Use a TVS device with a specified surge rating for transient protection instead of assuming this steady-state Zener can absorb an arbitrary pulse.

## Common mistakes

- **Omitting the series resistor.** A low-impedance source can overheat the diode.
- **Reversing the diode.** Forward bias clamps near a forward diode drop rather than 5.1 V.
- **Treating 5.1 V as exact across all conditions.** The datasheet range is measured at 5 mA under specific thermal conditions.

## Source

- [onsemi BZX79C2V4–BZX79C18 datasheet](https://www.onsemi.com/pdf/datasheet/bzx79c2v4-d.pdf); values shown apply to onsemi's BZX79C5V1 under its stated conditions. Check another vendor's datasheet separately.
