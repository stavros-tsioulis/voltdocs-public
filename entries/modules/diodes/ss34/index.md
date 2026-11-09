## Overview

The **SS34** is a Schottky barrier rectifier in a **SMC (DO-214AB)** package. The Vishay General Semiconductor datasheet rates it for **40 V repetitive peak reverse voltage** and **3 A average forward current** under its stated temperature and mounting conditions. It can be used for freewheel path, low-voltage rectifier, or polarity protection when its current, heat, and reverse-voltage margins fit the circuit.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 40 V | Maximum repetitive reverse peak |
| Average forward current, $I_{F(AV)}$ | 3 A | At specified lead temperature; see derating curve |
| Maximum forward voltage, $V_F$ | 0.5 V | At $I_F = 3$ A; pulsed test |
| Non-repetitive peak forward surge current, $I_{FSM}$ | 100 A | 8.3 ms single half-sine wave superimposed on rated load |
| Reverse current at rated blocking voltage, $I_R$ | 0.5 mA | At $V_R = 40$ V and 25 °C |

Do not use the single-cycle surge current as a continuous rating. The average-current limit requires the temperature or derating conditions in the source datasheet.

## Polarity and pinout

```pinout
ic
```

The **color band marks the cathode**; the opposite end is the anode. Current flows from anode to cathode in forward bias. The pinout IDs are functional terminal identifiers rather than a PCB pad-numbering rule.

## Typical connection

```text
Positive source ─── A |>| K ─── load
                         SS34
```

For a freewheel diode across an inductive load, place the **cathode toward the positive supply** and the anode toward the switched low side. It remains reverse-biased while the switch is on and carries decay current when the switch opens. Ensure the reverse voltage and surge current stay within the device limits.

## Design notes

- Estimate conduction loss using $P ≈ I_F V_F$ at the operating current. The table's forward voltage is measured at 3 A; consult the curve for other currents and temperatures.
- Reverse leakage rises with temperature, especially for Schottky parts. The 25 °C value is not a hot-junction limit.
- This Schottky diode avoids conventional silicon-diode reverse-recovery charge, but leakage current and junction capacitance still matter in switching circuits. Check the hot leakage and waveform against the datasheet.

## Common mistakes

- **Reversing the banded end.** A reversed rectifier blocks the desired current path.
- **Choosing by current rating alone.** Apply the datasheet derating curve to the actual lead or PCB temperature.
- **Treating the surge rating as repetitive.** The 100 A figure is for a single 8.3 ms half-cycle test.

## Source

- [Vishay General Semiconductor SS32–SS36 datasheet](https://www.vishay.com/docs/88751/ss32.pdf); figures above are for that manufacturer's part and test conditions. Check another vendor's datasheet before substituting.
