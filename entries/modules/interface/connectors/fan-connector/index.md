## Overview

A **PC-style fan connector** commonly has three or four positions. The three-wire connection carries ground, fan supply, and tachometer; a fourth wire adds PWM speed control. The voltage must match the fan model—5 V, 12 V, and 24 V products exist. A two-wire or JST-PH-style fan lead used by a 3D printer may have a different housing and assignment, so check that printer and fan before mating.

## Quick reference

| PC pin | Function | Typical direction at fan |
|---:|---|---|
| 1 | GND | Return |
| 2 | V+ | Supply input |
| 3 | TACH | Speed-pulse output |
| 4 | PWM | Speed-control input, four-wire only |

The displayed pinout is the **PC four-wire function order**, not a universal 3D-printer connector footprint. Noctua's four-wire examples use black, yellow, green, and blue respectively; other products may use different colors.

## Design and wiring

Provide a supply capable of the fan's startup current and observe its rated voltage. On PWM fans, the control input is separate from supply power; use the maker's PWM electrical and frequency guidance. A tachometer output may require a pull-up in the host circuit. Do not drive a tach output as an input.

Before plugging a printer fan into a PC header or adapter, verify connector series, pin numbering, supply voltage, and polarity with the fan and board documentation. Similar three- or four-position plastic housings are not proof of compatible wiring.

## Sources

- [Intel server four-pin fan-header assignment](https://cdrdv2-public.intel.com/840374/e81443002_sc5650hcbrp_tps_r12.pdf), pins 1–4.
- [Noctua PWM fan specification](https://cdn.noctua.at/preview/media/Noctua_PWM_specifications_white_paper.pdf), wire functions and tach/PWM behavior.
