## Overview

A **680 Ω** resistor opposes current without polarity. This entry describes a generic **¼ W, ±5%** through-hole part, rather than a particular manufacturer's series. It is useful for LED current limiting, signal damping, and low-resistance bias networks when the calculated dissipation stays within the part's rating.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| Nominal resistance | 680 Ω | Marked value at the manufacturer's reference temperature |
| Tolerance | ±5% | Initial resistance may be 646 Ω to 714 Ω |
| Rated power | 0.25 W | Check the chosen series' ambient-temperature derating curve |
| Polarity | None | Either lead may face the source or load |
| Four-band marking | Blue – Gray – Brown – Gold | Last gold band denotes ±5% |

## Terminals

```pinout
ic
```

The two leads are electrically interchangeable. Measure the resistance with the circuit unpowered; in-circuit parallel paths can make a meter read below the marked value.

## Value & markings

For a four-band part, read from the end opposite the spaced tolerance band. **Blue – Gray – Brown – Gold** means 6 and 8 as the first two digits, a ×10 multiplier, and ±5% tolerance. A five-band resistor uses three significant digits, so verify the band count before decoding. The [Vishay color chart](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf) documents the band meanings.

## Key parameters

| Parameter | Value | Unit | Conditions |
|---|---:|---|---|
| Nominal resistance | 680 | Ω | Printed or color-coded value |
| Initial tolerance | ±5 | % | 646 Ω to 714 Ω before temperature and aging effects |
| Power rating | 0.25 | W | Nominal part rating; operating temperature limits depend on the selected series |
| Current at 0.25 W | 19.17 | mA | Calculated as √(P/R); thermal limit only |
| Voltage at 0.25 W | 13.04 | V | Calculated as √(P×R); **not** a maximum working-voltage specification |

## Usage

At 5 V across this resistor, I = V/R = 5/680 = 7.35 mA and P = V²/R = 36.76 mW. For a series resistor, use the *voltage across the resistor* in these equations, rather than the supply voltage unless the full supply appears across it.

For two equal 680 Ω resistors, a series pair is 1.36 kΩ; a parallel pair is 340 Ω. In a divider, `Vout = Vin × Rbottom / (Rtop + Rbottom)`. Account for the load connected to `Vout`, which changes the effective bottom resistance.

## Common mistakes

- **Ignoring the circuit around the resistor.** For an LED, subtract the LED forward voltage from the supply before computing resistor current and power.
- **Using only the wattage to set a voltage limit.** The calculated 13.04 V is where this resistance would dissipate 0.25 W; the actual maximum working voltage is a separate, manufacturer-specific rating.
- **Ignoring tolerance.** A nominal 680 Ω part may initially measure anywhere from 646 Ω to 714 Ω. Use a tighter tolerance if a threshold or gain needs more accuracy.
- **Skipping thermal derating.** A ¼ W label does not promise 0.25 W at every ambient temperature. Check the selected manufacturer's datasheet and provide thermal margin.

## Notes & further reading

This is a **generic value entry**. Material, body size, pulse handling, temperature coefficient, maximum working voltage, and operating temperature cannot be established from “680Ω 1/4W 5%” alone; select and check a manufacturer's exact part before relying on those properties. Color-band decoding follows the [Vishay resistor color chart](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf).
