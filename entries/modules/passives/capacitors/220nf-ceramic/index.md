## Overview

A **220 nF ceramic capacitor** stores charge and responds to changing voltage. This entry describes a generic value and technology, not one manufacturer’s part number. Its useful applications include local decoupling and filtering. The dielectric is not specified by the value alone; choose C0G/NP0 for stable small-value timing or RF work, or check the chosen X5R/X7R part under DC bias.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| Nominal capacitance | 220 nF | 220000 pF = 220 nF = 0.22 µF |
| Dielectric / technology | ceramic | The dielectric is not specified by the value alone; choose C0G/NP0 for stable small-value timing or RF work, or check the chosen X5R/X7R part under DC bias. |
| Polarity | Nonpolarized | Either terminal can face either direction |
| Rated voltage | Not specified by this generic value; choose an exact part with an adequate rated voltage. | Never infer a rating from capacitance alone |
| Tolerance, ESR, leakage | Part-specific | Consult the exact series datasheet |

## Terminals

```pinout
ic
```

Both terminals are electrically interchangeable.

## Value & markings

A three-digit value code for this capacitance is `224` (first two significant digits and a power-of-ten multiplier in pF). Small chip capacitors may have no visible body marking; verify the reel label or part number. [TDK explains this code](https://product.tdk.com/en/system/files/dam/doc/product/capacitor/ceramic/mlcc/specification/mlccspec_serial_en.pdf).

## Key parameters

| Parameter | Value | Conditions |
|---|---:|---|
| Nominal capacitance | 220 nF | Before voltage, temperature, frequency, and aging effects |
| Reactance at 1 kHz | 723 Ω | Ideal calculation: `Xc = 1 / (2πfC)` |
| RC time constant with 10 kΩ | 2.2 ms | Ideal calculation: `τ = RC` |
| RC corner frequency with 10 kΩ | 72.3 Hz | Ideal calculation: `fc = 1 / (2πRC)` |

## Usage

X5R and X7R ceramic capacitance can decrease under DC bias. Use the manufacturer’s bias curve to check the effective capacitance at the working voltage. A 10 kΩ resistor with this nominal capacitor gives an ideal time constant of **2.2 ms** and a corner frequency of **72.3 Hz**. Real behavior depends on the chosen part and circuit impedance. In parallel, capacitances add; two nominal 220 nF parts give 440 nF before tolerance and other effects.

## Common mistakes

- **Assuming every 220 nF capacitor is interchangeable.** Do not size a regulator output or timing network from nominal capacitance alone when using X5R/X7R; DC bias and temperature can change the effective value.
- **Guessing the voltage rating from size or value.** The voltage rating, temperature range, tolerance, and package depend on the selected orderable part.
- **Treating the ideal RC calculation as a guaranteed circuit result.** Source/load resistance, effective capacitance, ESR, leakage, and frequency can shift the result.

## Notes & further reading

[Murata ceramic capacitor DC bias FAQ](https://www.murata.com/support/faqs/capacitor/ceramiccapacitor/char/0005). This source explains the technology; it is not a datasheet for every capacitor of this value. Select an orderable part and use its datasheet for electrical limits, footprint, marking, and life or reliability checks.
