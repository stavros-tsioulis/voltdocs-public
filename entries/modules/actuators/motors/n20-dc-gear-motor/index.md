## Overview

**N20-style gearmotor** describes a compact brushed DC motor with a small metal gearbox, not one electrical specification. Pololu's Micro Metal Gearmotor family is an example of this form factor: its gearbox cross section is 10 × 12 mm and its output is a 9 mm long, 3 mm diameter D shaft. Ratio, winding voltage, brush type, and encoder option vary by order code.

## Quick reference

| Property | Value | Scope |
|---|---:|---|
| Motor type | Brushed DC with reduction gearbox | N20-style form factor |
| Gearbox cross section | 10 × 12 mm | Pololu family example |
| Output shaft | 3 mm D shaft, 9 mm long | Pololu family example |
| Gear ratio | Model dependent | Confirm exact order code |
| Operating voltage and stall current | Model dependent | Confirm exact winding |
| Encoder pins | Optional, variant dependent | Not included in base two-terminal pinout |

## Connections and selection

The basic gearmotor has two motor terminals. Reverse the applied polarity to reverse output-shaft rotation. Drive it through an H-bridge sized for the chosen variant's stall current and allow for gear-train load limits. Encoder-equipped versions add separate supply and signal pins; their pinout belongs to the selected encoder variant and must not be inferred from the bare-motor terminals.

Select the ratio from required output speed and torque, then check the exact motor's electrical table and mechanical drawing. Higher reduction does not make the gear train indefinitely strong; Pololu gives explicit instantaneous torque limits for its family.

## Sources

- [Pololu Micro Metal Gearmotors](https://www.pololu.com/category/60/micro-metal-gearmotors), family dimensions, options, and gear-load guidance.
