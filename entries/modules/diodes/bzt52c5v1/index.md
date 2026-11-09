## Overview

The **BZT52C5V1** is a **5.1 V nominal Zener diode** in a SOD-123 package. Vishay specifies **4.85–5.36 V at 5 mA** test current and 25 °C ambient temperature. It can serve as a simple shunt reference or current-limited voltage clamp. Zener voltage changes with current and temperature, so the nominal number is not a regulated output across every load.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Nominal Zener voltage, $V_Z$ | 5.1 V | At $I_Z = 5$ mA |
| Specified Zener voltage range | 4.85–5.36 V | At $I_Z = 5$ mA; 25 °C ambient |
| Maximum dynamic resistance, $Z_Z$ | ≤ 60 Ω | At $I_Z = 5$ mA; 1 kHz |
| Power dissipation rating | 300 mW | On FR-4 with the recommended footprint |

The datasheet specifies reverse voltage at a leakage-current threshold rather than a maximum leakage at a fixed reverse voltage: **$V_R > 0.8$ V at $I_R = 100$ nA**.

## Polarity and pinout

```pinout
ic
```

The **cathode is the marked end** of the SOD-123 package; the opposite end is the anode. Pinout IDs here identify functional terminals rather than PCB pad numbering.

For positive-voltage shunt operation, the cathode faces the positive node and the anode faces the return path. Forward bias produces an ordinary diode drop, not the stated Zener voltage.

## Basic shunt connection

```text
Supply ── current-limiting R ──┬── clamped node / load
                              │
                            K │ BZT52C5V1
                            A │
Ground ────────────────────────┴── return
```

The resistor carries both load and Zener current. Estimate its current as $(V_{IN}-V_Z)/R$ and the diode current as that value minus load current. Check the lowest supply and highest load for enough Zener current; check the highest supply and lightest load for diode power $P_Z ≈ V_Z I_Z$. Apply the package's thermal derating and board or lead conditions, not just its room-temperature headline power.

## Selection notes

- The voltage range and dynamic resistance are specified at **5 mA**. A clamp running near leakage or knee current can have a substantially different voltage.
- The SOD-123 power rating depends on the thermal setup stated above. Keep margin for ambient temperature and actual copper or lead heat sinking.
- A steady-state Zener is not automatically suitable for a surge or ESD pulse; select a TVS part when a specified transient rating is required.

## Common mistakes

- **Omitting the series resistor.** Direct connection across a low-impedance source can exceed the diode's current or power rating.
- **Reversing the diode.** A forward-biased diode clamps near its forward drop instead of 5.1 V.
- **Assuming 5.1 V at any current.** The specified voltage range is tied to 5 mA and the stated temperature.

## Source

- [Vishay BZT52 family datasheet](https://www.vishay.com/docs/86342/bzt52.pdf); values above apply to Vishay parts and its stated test conditions. Check another vendor's datasheet before substituting.
