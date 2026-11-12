## Overview

**NEMA 23** identifies a stepper motor frame of roughly **57 × 57 mm**. Torque and current are set by the specific motor, not by the frame designation. The four-wire **StepperOnline 23HS30-3004S** is a representative 23HS bipolar motor with a 1.8° full step angle, 3 A rated phase current, and 1.89 N·m holding torque.

## Quick reference

| Parameter | Value | Scope |
|---|---:|---|
| Frame | 57 × 57 mm | NEMA 23 class |
| Body length | 76.5 mm | 23HS30-3004S example |
| Full step angle | 1.8° | 200 full steps/revolution for the example |
| Rated phase current | 3 A | Example only |
| Holding torque | 1.89 N·m | Example only, at rated current |
| Phase resistance | 1.13 Ω | Example only |
| Phase inductance | 4.8 mH ±20% | Example, measured at 1 kHz |
| Leads | Four | Example bipolar winding |

## Connections and selection

Connect one measured coil pair to the A outputs of a current-limited bipolar stepper driver and the other pair to B. The diagram's A1/A2 and B1/B2 labels are logical phase ends, not universal colors or physical pin numbers. Set the driver phase-current limit for the exact winding, check supply and driver voltage limits, and evaluate torque at the needed speed using the manufacturer's torque curve. Holding torque is measured at standstill and does not predict running torque.

NEMA 23 variants differ in length, shaft, lead count, current, and torque. Verify mounting and wiring against the exact part before installing it on a CNC axis.

## Sources

- [StepperOnline 23HS30-3004S product data](https://www.omc-stepperonline.com/nema-23-bipolar-1-8deg-1-9nm-269oz-in-3a-3-36v-57x57x76mm-4-wires-23hs30-3004s), dimensions and winding ratings.
