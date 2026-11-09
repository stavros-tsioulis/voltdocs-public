## Overview

A **100 µF tantalum capacitor** stores charge and responds to changing voltage. This entry describes a generic value and technology, not one manufacturer’s part number. Its useful applications include compact bulk decoupling where the selected part meets surge and voltage requirements. The title does not specify a voltage rating or tantalum technology.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| Nominal capacitance | 100 µF | 100000000 pF = 100000 nF = 100 µF |
| Dielectric / technology | tantalum | The title does not specify a voltage rating or tantalum technology. |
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
| Nominal capacitance | 100 µF | Before voltage, temperature, frequency, and aging effects |
| Reactance at 1 kHz | 1.59 Ω | Ideal calculation: `Xc = 1 / (2πfC)` |
| RC time constant with 10 kΩ | 1000 ms | Ideal calculation: `τ = RC` |
| RC corner frequency with 10 kΩ | 159 mHz | Ideal calculation: `fc = 1 / (2πRC)` |

## Usage

Tantalum capacitors are polarized. Confirm the positive marking on the selected package; do not assume an aluminum electrolytic’s stripe convention. Follow the chosen series’ voltage-derating and surge guidance. A 10 kΩ resistor with this nominal capacitor gives an ideal time constant of **1000 ms** and a corner frequency of **159 mHz**. Real behavior depends on the chosen part and circuit impedance. In parallel, capacitances add; two nominal 100 µF parts give 200 µF before tolerance and other effects.

## Common mistakes

- **Assuming every 100 µF capacitor is interchangeable.** Do not reverse a tantalum capacitor or apply the full printed rating without checking the maker’s derating guidance for the circuit and series.
- **Guessing the voltage rating from size or value.** The voltage rating, temperature range, tolerance, and package depend on the selected orderable part.
- **Treating the ideal RC calculation as a guaranteed circuit result.** Source/load resistance, effective capacitance, ESR, leakage, and frequency can shift the result.

## Notes & further reading

[KEMET tantalum and polymer capacitor FAQs](https://www.kemet.com/en/us/capacitors/polymer/tantalum-polymer-faqs).html. This source explains the technology; it is not a datasheet for every capacitor of this value. Select an orderable part and use its datasheet for electrical limits, footprint, marking, and life or reliability checks.
