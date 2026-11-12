## Overview

The **Omron D2F-01L** is an ultra-subminiature hinge-lever microswitch with a single-pole, double-throw (SPDT) contact set. Its gold-alloy crossbar contacts suit low-current detection circuits. The lever operates the internal snap-action contact: **COM** connects to **NC** in the normal, unpressed state and to **NO** when actuated.

## Quick reference

| Parameter | D2F-01L |
|---|---|
| Contact form | SPDT, COM / NC / NO |
| Actuator | Hinge lever |
| Contact material | Gold alloy |
| Minimum applicable load | 1 mA at 5 V DC (reference value) |
| Rated resistive load | 0.1 A at 30 V DC |

## Wiring and installation

For a digital input, use COM with either NO or NC according to the required idle state, and provide the input pull-up or pull-down. Debounce the signal in hardware or software if repeated transitions matter. Do not use the D2F-01 gold-contact variant as a substitute for the higher-current silver-contact D2F versions.

Check Omron's terminal drawing for the exact COM/NO/NC physical positions and the selected mounting option. Leave room for lever overtravel and avoid side-loading or forcing the actuator past its specified travel. Ratings assume the specified load and test conditions; inductive loads need separate protection and rating review.

## Sources

- [Omron D2F family datasheet](https://components.omron.com/sites/default/files/datasheet_pdf/B036-E1_0.pdf), D2F-01L variant, contact form, and electrical limits.
