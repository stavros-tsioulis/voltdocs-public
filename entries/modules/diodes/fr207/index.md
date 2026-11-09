## Overview

The **FR207** is a fast-recovery silicon rectifier in a **DO-15 axial** package. The Rectron datasheet rates it for **1000 V repetitive peak reverse voltage** and **2 A average forward current** under its stated temperature and mounting conditions. It can be used for rectification or a current-limited freewheel path when its current, heat, and reverse-voltage margins fit the circuit.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 1000 V | Maximum repetitive reverse peak |
| Average forward current, $I_{F(AV)}$ | 2 A | TA = 75 °C |
| Maximum forward voltage, $V_F$ | 1.3 V | At $I_F = 2$ A |
| Non-repetitive peak forward surge current, $I_{FSM}$ | 70 A | 8.3 ms single half-sine wave superimposed on rated load |
| Reverse current at rated blocking voltage, $I_R$ | 0.005 mA | At $V_R = 1000$ V and 25 °C |
| Maximum reverse-recovery time, $t_{rr}$ | 500 ns | $I_F = 0.5$ A, $I_R = -1$ A, $I_{RR} = -0.25$ A |

Do not use the single-cycle surge current as a continuous rating. The average-current limit requires the temperature or derating conditions in the source datasheet.

## Polarity and pinout

```pinout
ic
```

The **body band marks the cathode**; the opposite axial lead is the anode. Current flows from anode to cathode in forward bias. The pinout IDs are functional terminal identifiers rather than a PCB pad-numbering rule.

## Typical connection

```text
Positive source ─── A |>| K ─── load
                         FR207
```

For a freewheel diode across an inductive load, place the **cathode toward the positive supply** and the anode toward the switched low side. It remains reverse-biased while the switch is on and carries decay current when the switch opens. Ensure the reverse voltage and surge current stay within the device limits.

## Design notes

- Estimate conduction loss using $P ≈ I_F V_F$ at the operating current. The table's forward voltage is measured at 2 A; consult the curve for other currents and temperatures.
- Reverse leakage rises with temperature, especially for Schottky parts. The 25 °C value is not a hot-junction limit.
- The fast-recovery rating is measured with the specified current-switching test. Check reverse-recovery losses and temperature in the actual switching circuit.

## Common mistakes

- **Reversing the banded end.** A reversed rectifier blocks the desired current path.
- **Choosing by current rating alone.** Apply the datasheet derating curve to the actual lead or PCB temperature.
- **Treating the surge rating as repetitive.** The 70 A figure is for a single 8.3 ms half-cycle test.

## Source

- [Rectron FR201–FR207 datasheet](https://www.rectron.com/public/product_datasheets/fr201-fr207.pdf); figures above are for that manufacturer's part and test conditions. Check another vendor's datasheet before substituting.
