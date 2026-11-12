## Overview

The **Mabuchi RS-380SH** is a brushed DC motor family. The documented **RS-380SH-4535** winding operates over 3–6 V and has a 6 V nominal rating. At 6 V, Mabuchi lists 18,000 rpm no-load speed, 0.8 A no-load current, and **24 A stall current**. The earlier draft's RF-500TB comparison was misleading: that is a different Mabuchi motor family.

## Quick reference

| Parameter | Value | Scope |
|---|---:|---|
| Operating voltage | 3–6 V | RS-380SH-4535 |
| Nominal voltage | 6 V | RS-380SH-4535 |
| No-load speed | 18,000 rpm | At 6 V |
| No-load current | 0.8 A | At 6 V |
| Maximum-efficiency point | 15,220 rpm, 4.38 A, 11.7 mN·m | At 6 V |
| Stall torque | 75.6 mN·m | At 6 V |
| Stall current | 24 A | At 6 V |
| Body size | Approximately 27.7 mm diameter × 37.8 mm long | Mabuchi catalog outline |

## Connections and use

Connect the two motor terminals to a driver that can reverse polarity if bidirectional motion is required. Size the switch, wiring, and supply for startup and possible stall current; 0.8 A is only the unloaded running value. Use appropriate inductive transient handling and supply decoupling. A prolonged stall can overheat the motor. Rotation, shaft, and mounting details should be checked against the exact winding's drawing.

The suffix **4535** matters. Do not apply these values to a bare RS-380SH label whose winding is unknown.

## Sources

- [Mabuchi RS-380SH-4535 product data](https://product.mabuchi-motor.com/detail.html?id=100), voltage, performance table, and construction.
- [Mabuchi product search table](https://product.mabuchi-motor.com/result.html), body dimensions.
