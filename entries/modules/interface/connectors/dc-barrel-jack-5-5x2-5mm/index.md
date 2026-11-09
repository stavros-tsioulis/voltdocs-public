## Overview

A 5.5×2.5 mm DC barrel jack mates with a plug having a nominal 5.5 mm outer sleeve and 2.5 mm inner contact. It provides separate **center** and **outer-sleeve** circuits. Some jack models add a switched contact that changes state on plug insertion.

## Contact functions

| Contact | Function |
|---|---|
| Center | Mates with the plug's inner contact |
| Sleeve | Mates with the plug's outer contact |
| Optional switch | May be used for plug detection or disconnecting an internal source |

The connector does not define voltage or polarity. Check the supply's polarity marking. Jack pin numbers and the switch's normal state depend on the selected model; verify its schematic rather than inferring them from PCB-lug position.

## Selection

Match the 2.5 mm inner and 5.5 mm outer dimensions, insertion depth, mounting style and the exact jack's electrical rating. A 2.1 mm plug is a different nominal size and can make an unreliable fit. The 2.5 mm dimension alone does not imply a higher current rating.

## Common mistakes

- Assuming every 5.5 mm outer barrel plug fits properly.
- Interpreting an optional third contact as a second sleeve terminal.
- Inferring center-positive polarity without checking the supply and equipment.
- Reusing a PCB footprint across different jack models without a drawing check.

## Source

- [Same Sky DC connector selection guide](https://www2.sameskydevices.com/blog/how-to-select-a-dc-power-connector)
