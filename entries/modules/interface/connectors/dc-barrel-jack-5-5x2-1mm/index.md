## Overview

A 5.5×2.1 mm DC barrel jack mates with a plug having a nominal 5.5 mm outer sleeve and 2.1 mm inner contact. It provides separate **center** and **outer-sleeve** circuits. Some jack models add a normally closed switch contact that changes state when a plug is inserted.

## Contact functions

| Contact | Function |
|---|---|
| Center | Mates with the plug's inner contact |
| Sleeve | Mates with the plug's outer contact |
| Optional switch | Typically disconnects an internal source when the plug is inserted; behavior varies by model |

The connector geometry does not impose center-positive polarity. Check the supply's polarity marking and the equipment schematic. Jack pin numbers, switch topology, mounting holes, depth and current rating come from the exact manufacturer's drawing.

## Selection

Match **both** plug diameters and insertion depth, then check the selected jack's voltage/current rating, mounting method and switch behavior. A 2.5 mm center-hole plug may feel loose on a 2.1 mm center pin; do not treat the two nominal sizes as interchangeable.

## Common mistakes

- Assuming center-positive wiring from the connector alone.
- Assuming a third PCB lug is another ground lug; it may be a switched contact.
- Using the same footprint for different jack bodies without comparing drawings.
- Selecting on outer diameter alone while overlooking the center-contact size.

## Source

- [Same Sky DC connector selection guide](https://www2.sameskydevices.com/blog/how-to-select-a-dc-power-connector)
