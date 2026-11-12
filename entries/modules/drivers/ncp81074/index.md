## Overview

The **NCP81074A/B** is a single-channel, high-current low-side MOSFET gate driver. It has separate source (`OUTH`) and sink (`OUTL`) outputs so the gate turn-on and turn-off paths can use different resistors. Both the SOIC-8 and 2 × 2 mm DFN-8 versions use the same pin functions.

The two input variants differ in their switching threshold: **A** uses a fixed digital threshold; **B** uses a threshold based on `VDD`. They do not have different pinouts. The driver supply operates from **4.5 V to 20 V**.

## Pinout (8-pin package, top view)

```
        ┌─────────────┐
   IN+ ─│ 1         8 │─ IN−
   GND ─│ 2         7 │─ VDD
   GND ─│ 3         6 │─ VDD
  OUTL ─│ 4         5 │─ OUTH
        └─────────────┘
```

| Pin | Name | Function |
|---|---|---|
| 1 | `IN+` | Non-inverting logic input; tie to VDD if unused |
| 2, 3 | `GND` | Driver ground; connect close to the power MOSFET source |
| 4 | `OUTL` | Gate-discharge (sink) output |
| 5 | `OUTH` | Gate-charge (source) output |
| 6, 7 | `VDD` | Gate-driver supply, 4.5–20 V |
| 8 | `IN−` | Inverting logic input; tie to ground if unused |

## Connection notes

- Bypass `VDD` to `GND` near the device. Both VDD pins and both GND pins are active supply connections.
- Connect `OUTH` and `OUTL` to the MOSFET gate through the desired turn-on and turn-off paths. They are separate source and sink outputs, not two independent channels.
- Drive one logic input and tie the unused input to its inactive level. Do not leave either input floating.

[Source: onsemi NCP81074A/B datasheet](https://www.onsemi.com/download/data-sheet/pdf/ncp81074-d.pdf)
