## Overview

The **1N4750A** is a **27 V nominal Zener diode** in an axial package. The onsemi datasheet specifies a Zener voltage of **25.65 to 28.35 V** at **9.5 mA test current**, corresponding to the part's ±5% voltage selection. Its power limit is **1000 mW** under the stated thermal conditions.

Use it as a shunt voltage reference or a simple low-power clamp with a current-limiting resistor. The voltage varies with current and temperature; the nominal value is not a precision output over all operating conditions. For accurate regulation under varying load, check the Zener impedance and current budget.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Nominal Zener voltage, $V_Z$ | 27 V | At $I_Z = 9.5$ mA |
| Specified Zener voltage range | 25.65–28.35 V | At $I_Z = 9.5$ mA; lead temperature 30 ±1 °C |
| Maximum Zener impedance, $Z_Z$ | 35 Ω | At $I_Z = 9.5$ mA |
| Maximum reverse leakage, $I_R$ | 5 µA | At $V_R = 20.6$ V |
| Power dissipation limit, $P_D$ | 1000 mW | 1 W at cathode-lead temperature ≤ 50 °C with 3/8 in leads; derate 6.67 mW/°C above 50 °C |
| Operating junction temperature | −65 to +200 °C | Datasheet absolute rating |

## Polarity and pinout

```pinout
ic
```

| Lead | Function | How to identify it |
|---|---|---|
| Cathode (`K`) | Reverse-biased positive terminal for Zener operation | Lead nearest the polarity band |
| Anode (`A`) | Return terminal for Zener operation | Unbanded lead |

In a Zener clamp, place the cathode toward the positive node and the anode toward ground. In forward bias it behaves like an ordinary silicon diode and does **not** produce the stated Zener voltage.

## Basic shunt connection

```text
Positive supply ── R ──┬── regulated or clamped node
                       │
                     K │ 1N4750A
                     A │
                       │
Ground ────────────────┴── load return
```

The resistor limits current through the diode. With a load connected to the node, $I_R = (V_{IN} - V_Z)/R$ and $I_Z = I_R - I_{LOAD}$. Select $R$ so the diode still conducts at the lowest supply and highest load, while its worst-case power $P_Z ≈ V_Z I_Z$ stays below the **derated** power limit at the hottest expected conditions. Account for the actual voltage range, resistor tolerance, and source variation.

## Choosing a Zener current

- The datasheet's 9.5 mA test current is where the 25.65–28.35 V range and 35 Ω impedance are specified. At a much lower current the voltage may differ substantially.
- The 1000 mW rating depends on lead temperature or ambient derating. It is a device power limit, not a recommended continuous operating point.
- For transient suppression, check energy and pulse ratings. A small Zener used for steady-state shunt regulation should not be assumed to replace a surge-rated TVS diode.

## Common mistakes

- **Connecting the banded end to ground in a positive shunt circuit.** That forward-biases the diode and clamps near a diode drop rather than 27 V.
- **Omitting the series resistor.** A Zener connected directly across a low-impedance supply can exceed its current and power limits.
- **Assuming the nominal voltage at any current.** The ±5% voltage range is specified at 9.5 mA with the lead at 30 ±1 °C.

## Notes

- Source: [onsemi 1N4750A family datasheet](https://www.onsemi.com/pdf/datasheet/1n4736at-d.pdf). Its package, test conditions, and derating rules apply to the figures above; check another manufacturer's datasheet before substituting a different vendor's part.
