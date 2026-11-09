## Overview

A **1000 µF aluminum electrolytic capacitor** stores charge and responds to changing voltage. This entry describes a generic value and technology, not one manufacturer’s part number. Its useful applications include bulk rail storage and low-frequency smoothing. The title does not identify a voltage rating, can size, ripple-current limit, or endurance grade.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| Nominal capacitance | 1000 µF | 1000000000 pF = 1000000 nF = 1000 µF |
| Dielectric / technology | aluminum electrolytic | The title does not identify a voltage rating, can size, ripple-current limit, or endurance grade. |
| Polarity | Polarized | Check the selected part’s polarity marking |
| Rated voltage | Not specified by this generic value; choose an exact part with an adequate rated voltage. | Never infer a rating from capacitance alone |
| Tolerance, ESR, leakage | Part-specific | Consult the exact series datasheet |

## Terminals

This entry has no package-specific pinout. Identify the positive and negative terminals from the selected part’s markings and datasheet before wiring it.

## Value & markings

The body commonly prints the capacitance and voltage rating. Identify polarity from the selected manufacturer’s marking diagram; this generic entry does not define a physical lead position.

## Key parameters

| Parameter | Value | Conditions |
|---|---:|---|
| Nominal capacitance | 1000 µF | Before voltage, temperature, frequency, and aging effects |
| Reactance at 1 kHz | 159 mΩ | Ideal calculation: `Xc = 1 / (2πfC)` |
| RC time constant with 10 kΩ | 10 s | Ideal calculation: `τ = RC` |
| RC corner frequency with 10 kΩ | 15.9 mHz | Ideal calculation: `fc = 1 / (2πRC)` |

## Usage

Aluminum electrolytics are polarized. Connect the marked negative terminal to the lower potential, and select a part whose rated voltage, ripple-current rating, and lifetime suit the circuit. A 10 kΩ resistor with this nominal capacitor gives an ideal time constant of **10 s** and a corner frequency of **15.9 mHz**. Real behavior depends on the chosen part and circuit impedance. In parallel, capacitances add; two nominal 1000 µF parts give 2000 µF before tolerance and other effects.

## Common mistakes

- **Assuming every 1000 µF capacitor is interchangeable.** Reverse polarity, excessive ripple current, or a voltage spike above the part rating can damage an electrolytic; use the exact series datasheet.
- **Guessing the voltage rating from size or value.** The voltage rating, temperature range, tolerance, and package depend on the selected orderable part.
- **Treating the ideal RC calculation as a guaranteed circuit result.** Source/load resistance, effective capacitance, ESR, leakage, and frequency can shift the result.

## Notes & further reading

[Nichicon aluminum electrolytic application guidelines](https://www.nichicon.co.jp/english/products/pdf/aluminum-e).pdf. This source explains the technology; it is not a datasheet for every capacitor of this value. Select an orderable part and use its datasheet for electrical limits, footprint, marking, and life or reliability checks.
