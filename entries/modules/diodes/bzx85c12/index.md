## Overview

The **BZX85C12** is a **12 V nominal Zener diode** in a DO-41 (DO-204AL) package. Vishay specifies **11.4–12.7 V at 20 mA** test current and 25 °C ambient temperature. It can serve as a simple shunt reference or current-limited voltage clamp. Zener voltage changes with current and temperature, so the nominal number is not a regulated output across every load.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Nominal Zener voltage, $V_Z$ | 12 V | At $I_Z = 20$ mA |
| Specified Zener voltage range | 11.4–12.7 V | At $I_Z = 20$ mA; 25 °C ambient |
| Maximum dynamic resistance, $Z_Z$ | < 9 Ω | At $I_Z = 20$ mA; 1 kHz |
| Power dissipation rating | 1300 mW | Leads 4 mm from case held at ambient temperature; see datasheet rating condition |

Maximum reverse leakage is **< 0.5 µA** at **$V_R = 9.1$ V** and 25 °C.

## Polarity and pinout

```pinout
ic
```

The **banded lead is the cathode**; the unbanded lead is the anode. Pinout IDs here identify functional leads rather than a footprint numbering standard.

For positive-voltage shunt operation, the cathode faces the positive node and the anode faces the return path. Forward bias produces an ordinary diode drop, not the stated Zener voltage.

## Basic shunt connection

```text
Supply ── current-limiting R ──┬── clamped node / load
                              │
                            K │ BZX85C12
                            A │
Ground ────────────────────────┴── return
```

The resistor carries both load and Zener current. Estimate its current as $(V_{IN}-V_Z)/R$ and the diode current as that value minus load current. Check the lowest supply and highest load for enough Zener current; check the highest supply and lightest load for diode power $P_Z ≈ V_Z I_Z$. Apply the package's thermal derating and board or lead conditions, not just its room-temperature headline power.

## Selection notes

- The voltage range and dynamic resistance are specified at **20 mA**. A clamp running near leakage or knee current can have a substantially different voltage.
- The DO-41 (DO-204AL) power rating depends on the thermal setup stated above. Keep margin for ambient temperature and actual copper or lead heat sinking.
- A steady-state Zener is not automatically suitable for a surge or ESD pulse; select a TVS part when a specified transient rating is required.

## Common mistakes

- **Omitting the series resistor.** Direct connection across a low-impedance source can exceed the diode's current or power rating.
- **Reversing the diode.** A forward-biased diode clamps near its forward drop instead of 12 V.
- **Assuming 12 V at any current.** The specified voltage range is tied to 20 mA and the stated temperature.

## Source

- [Vishay BZX85 family datasheet](https://www.vishay.com/docs/85607/bzx85.pdf); values above apply to Vishay parts and its stated test conditions. Check another vendor's datasheet before substituting.
