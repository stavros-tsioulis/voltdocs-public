## Overview

A **22 Ω** resistor opposes current without polarity. This entry describes a generic **¼ W, ±5%** through-hole part, rather than a particular manufacturer's series. It is useful for low-value current sensing, damping, or current limiting where the power calculation permits it when the calculated dissipation stays within the part's rating.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| Nominal resistance | 22 Ω | Marked value at the manufacturer's reference temperature |
| Tolerance | ±5% | Initial resistance may be 20.9 Ω to 23.1 Ω |
| Rated power | 0.25 W | Check the chosen series' ambient-temperature derating curve |
| Polarity | None | Either lead may face the source or load |
| Four-band marking | Red – Red – Black – Gold | Last gold band denotes ±5% |

## Terminals

```pinout
ic
```

The two leads are electrically interchangeable. Measure the resistance with the circuit unpowered; in-circuit parallel paths can make a meter read below the marked value.

## Value & markings

For a four-band part, read from the end opposite the spaced tolerance band. **Red – Red – Black – Gold** means 2 and 2 as the first two digits, a ×1 multiplier, and ±5% tolerance. A five-band resistor uses three significant digits, so verify the band count before decoding. The [Vishay color chart](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf) documents the band meanings.

## Key parameters

| Parameter | Value | Unit | Conditions |
|---|---:|---|---|
| Nominal resistance | 22 | Ω | Printed or color-coded value |
| Initial tolerance | ±5 | % | 20.9 Ω to 23.1 Ω before temperature and aging effects |
| Power rating | 0.25 | W | Nominal part rating; operating temperature limits depend on the selected series |
| Current at 0.25 W | 106.60 | mA | Calculated as √(P/R); thermal limit only |
| Voltage at 0.25 W | 2.35 | V | Calculated as √(P×R); **not** a maximum working-voltage specification |

## Usage

At 1.17 V across this resistor, I = V/R = 1.17/22 = 53.18 mA and P = V²/R = 62.22 mW. For a series resistor, use the *voltage across the resistor* in these equations, rather than the supply voltage unless the full supply appears across it.

For two equal 22 Ω resistors, a series pair is 44 Ω; a parallel pair is 11 Ω. In a divider, `Vout = Vin × Rbottom / (Rtop + Rbottom)`. Account for the load connected to `Vout`, which changes the effective bottom resistance.

## Common mistakes

- **Ignoring the circuit around the resistor.** A low resistance can draw substantial current: check the source, resistor dissipation, and wire or trace ratings before applying a supply.
- **Using only the wattage to set a voltage limit.** The calculated 2.35 V is where this resistance would dissipate 0.25 W; the actual maximum working voltage is a separate, manufacturer-specific rating.
- **Ignoring tolerance.** A nominal 22 Ω part may initially measure anywhere from 20.9 Ω to 23.1 Ω. Use a tighter tolerance if a threshold or gain needs more accuracy.
- **Skipping thermal derating.** A ¼ W label does not promise 0.25 W at every ambient temperature. Check the selected manufacturer's datasheet and provide thermal margin.

## Notes & further reading

This is a **generic value entry**. Material, body size, pulse handling, temperature coefficient, maximum working voltage, and operating temperature cannot be established from “22Ω 1/4W 5%” alone; select and check a manufacturer's exact part before relying on those properties. Color-band decoding follows the [Vishay resistor color chart](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf).
