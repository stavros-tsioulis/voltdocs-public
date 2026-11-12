## Overview

The **Bourns MF-SM150** is a surface-mount polymer PTC resettable overcurrent protector. It holds up to **1.5 A at 23 °C** under its rated conditions and enters a high-resistance state under a large enough overload. The part is nonpolarized. Unlike a one-time fuse, it can recover toward low resistance after the fault is removed and it cools.

This entry corrects the imported draft's **MF-SM160** name: Bourns's MF-SM series datasheet lists **MF-SM150** and **MF-SM200**, but no MF-SM160. Do not use this article as a specification for a component marked MF-SM160 without identifying its actual manufacturer and datasheet.

## Quick reference

| Parameter | Value |
|---|---|
| Hold current at 23 °C | 1.50 A |
| Trip current at 23 °C | 3.00 A |
| Maximum voltage | 15 V |
| Maximum fault current | 100 A |
| Minimum initial resistance at 23 °C | 0.06 Ω |
| Maximum resistance one hour after trip | 0.25 Ω |
| Maximum trip time | 5 s at 8 A and 23 °C |
| Typical power dissipation when tripped | 1.9 W at 23 °C |
| Operating temperature | −40 to +85 °C |

## Application guidance

Place the PTC **in series** with the power path. Check normal load and startup currents against the hold and trip behavior at the board's actual temperature. Bourns's thermal-derating table gives an MF-SM150 hold current of **1.25 A at 40 °C** and **0.68 A at 85 °C**. The 5 s maximum trip time is measured at **8 A**, not at every overload current. Allow for the normal voltage drop, heat, and the higher resistance that may persist after a trip.

A tripped PTC continues passing limited current. Ensure the circuit tolerates that state and possible automatic recovery. Verify the available fault current and voltage against the maximum ratings; a PTC is not a drop-in substitute for a fuse where full disconnection or a specified breaking capacity is required. Use the datasheet's mechanical and reflow information for pad design.

## Source

- [Bourns MF-SM series datasheet](https://www.bourns.com/docs/product-datasheets/mf-sm.pdf), MF-SM150 electrical row, thermal derating, and outline.
