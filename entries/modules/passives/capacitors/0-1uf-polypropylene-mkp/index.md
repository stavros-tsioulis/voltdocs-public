## Overview

A **100 nF polypropylene (MKP) capacitor** stores charge and responds to changing voltage. This entry describes a generic value and technology, not one manufacturer’s part number. Its useful applications include low-loss signal coupling and RC filtering. MKP denotes polypropylene film.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| Nominal capacitance | 100 nF | 100000 pF = 100 nF = 0.1 µF |
| Dielectric / technology | polypropylene (MKP) | MKP denotes polypropylene film. |
| Polarity | Nonpolarized | Either terminal can face either direction |
| Rated voltage | Not specified by this generic value; choose an exact part with an adequate rated voltage. | Never infer a rating from capacitance alone |
| Tolerance, ESR, leakage | Part-specific | Consult the exact series datasheet |

## Terminals

```pinout
ic
```

Both terminals are electrically interchangeable.

## Value & markings

A printed `104` value code, where present, means 100000 pF. The package may also print its voltage rating and tolerance; read the actual series label.

## Key parameters

| Parameter | Value | Conditions |
|---|---:|---|
| Nominal capacitance | 100 nF | Before voltage, temperature, frequency, and aging effects |
| Reactance at 1 kHz | 1.59 kΩ | Ideal calculation: `Xc = 1 / (2πfC)` |
| RC time constant with 10 kΩ | 1 ms | Ideal calculation: `τ = RC` |
| RC corner frequency with 10 kΩ | 159 Hz | Ideal calculation: `fc = 1 / (2πRC)` |

## Usage

Film capacitors are generally nonpolarized. Polyester and polypropylene have different loss and stability behavior; choose a rated series for the application. A 10 kΩ resistor with this nominal capacitor gives an ideal time constant of **1 ms** and a corner frequency of **159 Hz**. Real behavior depends on the chosen part and circuit impedance. In parallel, capacitances add; two nominal 100 nF parts give 200 nF before tolerance and other effects.

## Common mistakes

- **Assuming every 100 nF capacitor is interchangeable.** A generic film capacitor is not automatically safe across AC mains. Use an appropriately certified X or Y safety capacitor where required.
- **Guessing the voltage rating from size or value.** The voltage rating, temperature range, tolerance, and package depend on the selected orderable part.
- **Treating the ideal RC calculation as a guaranteed circuit result.** Source/load resistance, effective capacitance, ESR, leakage, and frequency can shift the result.

## Notes & further reading

[TDK film capacitor technical information](https://www.tdk-electronics.tdk.com/download/537974/480aeb04c789e45ef5bb9681513474ba/pdf-generaltechnicalinformation).pdf. This source explains the technology; it is not a datasheet for every capacitor of this value. Select an orderable part and use its datasheet for electrical limits, footprint, marking, and life or reliability checks.
