## Overview

**NEMA 14** identifies a stepper motor frame of roughly **35 × 35 mm**; it does not determine current, torque, body length, or lead count. This entry uses the four-wire **StepperOnline 14HS17-0504S** as a representative 14HS bipolar motor. That model has a 1.8° full step angle, 0.5 A rated current per phase, and 23 N·cm holding torque.

## Quick reference

| Parameter | Value | Scope |
|---|---:|---|
| Frame | 35 × 35 mm | NEMA 14 class |
| Body length | 42 mm | 14HS17-0504S example |
| Full step angle | 1.8° | 200 full steps/revolution for the example |
| Rated phase current | 0.5 A | Example only |
| Holding torque | 23 N·cm | Example only, at rated current |
| Phase resistance | 15 Ω | Example only |
| Phase inductance | 26 mH ±20% | Example, measured at 1 kHz |
| Leads | Four | Example bipolar winding |

## Connections and selection

The four leads make two independent coils. The logical A1/A2 pair goes to one output phase of a current-limited bipolar stepper driver, and B1/B2 goes to the other. Confirm actual lead colors or find each pair with an ohmmeter; the pinout here is a functional diagram, not a connector pin order. Set the driver's phase-current limit to the selected motor's rating or lower, then check winding temperature under the real duty cycle.

Other NEMA 14 motors include different lengths, currents, 0.9° step angles, and six-wire variants. Check the exact part before choosing a driver, mount, and shaft coupling.

## Sources

- [StepperOnline 14HS17-0504S product data](https://www.omc-stepperonline.com/nema-14-bipolar-1-8deg-23ncm-32-6oz-in-0-5a-7-5v-35x35x42mm-4-wires-14hs17-0504s), dimensions and winding ratings.
