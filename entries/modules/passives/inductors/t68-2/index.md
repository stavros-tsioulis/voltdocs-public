## Overview

The **Micrometals T68-2** is an unwound **Mix-2 iron-powder toroid**. It is a magnetic core for a user-wound inductor, not a fixed-value inductor. There are no supplied leads or terminals; wire gauge, turns, winding layout, and operating conditions determine the completed part's ratings.

## Quick reference

| Core property | Value | Condition |
|---|---:|---|
| Outside diameter | 17.53 mm nominal bare | 18.03 mm maximum after coating |
| Inside diameter | 9.40 mm nominal bare | 8.89 mm minimum after coating |
| Height | 4.83 mm nominal bare | 5.33 mm maximum after coating |
| Initial permeability | 10 reference | Mix-2 material |
| Inductance factor, A_L | 5.7 nH/turn² nominal, ±5% | 100-turn test winding at 1 MHz, 1.0 V |
| Effective cross-section | 0.179 cm² | Manufacturer magnetic dimension |

## Winding and selection

For an initial low-signal estimate, **L ≈ A_L × N²**. A 10-turn winding therefore starts near **0.57 µH**. Bias, frequency, AC flux, winding capacitance, and nearby conductors can change the measured result. The larger diameter gives more winding space than T50-2. It can form a tuned or filter inductor when the selected wire and turn count yield the required inductance and Q. Consult the manufacturer's core-loss and DC-bias curves before relying on the core at elevated current or RF power.

The red/clear epoxy coating insulates the core during winding, but the completed coil's insulation and thermal limits depend on its construction. A bare core has no pinout, polarity, or universal current rating.

## Sources

- [Micrometals T68-2 datasheet](https://datasheets.micrometals.com/T68-2-DataSheet.pdf), dimensions, A_L test conditions, winding table, and loss/bias curves.
