## Overview

A **1 MΩ** resistor opposes current without polarity. This entry describes a generic **¼ W, ±5%** through-hole part, rather than a particular manufacturer's series. It is useful for high-impedance biasing, low-current pull networks, and timing circuits when the calculated dissipation stays within the part's rating.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| Nominal resistance | 1 MΩ | Marked value at the manufacturer's reference temperature |
| Tolerance | ±5% | Initial resistance may be 950 kΩ to 1.05 MΩ |
| Rated power | 0.25 W | Check the chosen series' ambient-temperature derating curve |
| Polarity | None | Either lead may face the source or load |
| Four-band marking | Brown – Black – Green – Gold | Last gold band denotes ±5% |

## Terminals

```pinout
ic
```

The two leads are electrically interchangeable. Measure the resistance with the circuit unpowered; in-circuit parallel paths can make a meter read below the marked value.

## Value & markings

For a four-band part, read from the end opposite the spaced tolerance band. **Brown – Black – Green – Gold** means 1 and 0 as the first two digits, a ×100000 multiplier, and ±5% tolerance. A five-band resistor uses three significant digits, so verify the band count before decoding. The [Vishay color chart](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf) documents the band meanings.

## Key parameters

| Parameter | Value | Unit | Conditions |
|---|---:|---|---|
| Nominal resistance | 1000000 | Ω | Printed or color-coded value |
| Initial tolerance | ±5 | % | 950 kΩ to 1.05 MΩ before temperature and aging effects |
| Power rating | 0.25 | W | Nominal part rating; operating temperature limits depend on the selected series |
| Current at 0.25 W | 0.50 | mA | Calculated as √(P/R); thermal limit only |
| Voltage at 0.25 W | 500.00 | V | Calculated as √(P×R); **not** a maximum working-voltage specification |

## Usage

At 5 V across this resistor, I = V/R = 5/1000000 = 5 µA and P = V²/R = 25 µW. For a series resistor, use the *voltage across the resistor* in these equations, rather than the supply voltage unless the full supply appears across it.

For two equal 1 MΩ resistors, a series pair is 2 MΩ; a parallel pair is 500 kΩ. In a divider, `Vout = Vin × Rbottom / (Rtop + Rbottom)`. Account for the load connected to `Vout`, which changes the effective bottom resistance.

## Common mistakes

- **Ignoring the circuit around the resistor.** At high resistance, input leakage, board contamination, and measurement loading can noticeably shift circuit behavior.
- **Using only the wattage to set a voltage limit.** The calculated 500.00 V is where this resistance would dissipate 0.25 W; the actual maximum working voltage is a separate, manufacturer-specific rating.
- **Ignoring tolerance.** A nominal 1 MΩ part may initially measure anywhere from 950 kΩ to 1.05 MΩ. Use a tighter tolerance if a threshold or gain needs more accuracy.
- **Skipping thermal derating.** A ¼ W label does not promise 0.25 W at every ambient temperature. Check the selected manufacturer's datasheet and provide thermal margin.

## Notes & further reading

This is a **generic value entry**. Material, body size, pulse handling, temperature coefficient, maximum working voltage, and operating temperature cannot be established from “1MΩ 1/4W 5%” alone; select and check a manufacturer's exact part before relying on those properties. Color-band decoding follows the [Vishay resistor color chart](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf).
