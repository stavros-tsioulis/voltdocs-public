## Overview

Female socket strips provide individual spring contacts on 2.54 mm centers. They mate with compatible male posts and can be soldered to a board or supplied in other tail styles. The plastic body does not connect adjacent sockets electrically.

## Selection

| Item | Check on the exact part |
|---|---|
| Positions and rows | Match the board or header layout |
| Accepted post size and insertion depth | Verify against the male header |
| Tail style and height | Through-hole, surface-mount, straight and right-angle variants exist |
| Plating and mating cycles | Select for the expected environment and service |
| Electrical rating | Use the complete mated connector's specification |

Samtec's SSW family is one 2.54 mm socket example and is offered in several row and termination choices. An Arduino stacking socket additionally needs the correct long tail and stack height; “2.54 mm” alone does not guarantee fit.

## Wiring and layout

Every cavity corresponds to one separate circuit. Assign signals from the host PCB or cable drawing, identify its pin-1 convention, and verify the footprint from the selected manufacturer's drawing. A generic socket strip has no fixed voltage, polarity or signal pinout.

## Common mistakes

- Selecting by pitch alone while overlooking post geometry or socket depth.
- Treating the socket body as an electrical bus.
- Assuming a standard short-tail socket gives enough clearance for a stacking board.
- Applying a single model's current rating to every 2.54 mm socket strip.

## Source

- [Samtec SSW socket family](https://www.samtec.com/products/ssw)
