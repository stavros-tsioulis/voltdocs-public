## Overview

A 2×40 unshrouded pin header has **40 positions in each of two rows**, for 80 separate electrical contacts. It is a cut-to-length or board-to-board interconnect format, not a predefined GPIO signal map. A Raspberry Pi 40-pin GPIO header is **2×20** at 2.54 mm pitch; a 2×40 strip can be cut to that length if its post length and mounting style suit the board.

## Mechanical and electrical selection

| Item | Description |
|---|---|
| Contact arrangement | Two rows × 40 positions = 80 contacts before cutting |
| Pitch | 2.54 mm between adjacent positions and rows |
| Common post style | 0.635 mm square posts in Samtec TSW, one example family |
| Orientation | Straight and right-angle variants exist |
| Mating | Match socket contact geometry, insertion depth and row count |

The header carries no intrinsic power, ground or GPIO assignment. Electrical ratings depend on the exact manufacturer's part number, plating, mating socket, number of energized contacts and environment. Use the selected part's drawing and product specification for PCB holes, post length and current rating.

## Wiring and footprint

Keep both rows aligned while cutting. Verify the board's physical pin-1 marker and the mating cable or socket orientation before routing a PCB. For a Raspberry Pi, obtain the actual 2×20 signal map from the board documentation; a bare 2×40 header does not define it.

## Common mistakes

- Calling 2×40 a 40-pin connector: it has 80 contacts.
- Assigning Raspberry Pi signals to the entire 2×40 strip.
- Assuming all 2.54 mm headers have the same tail length, plating or current rating.
- Mirroring a two-row footprint when viewing the mating face instead of the PCB side.

## Sources

- [Samtec TSW header family](https://www.samtec.com/products/tsw)
- [Raspberry Pi GPIO header documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)
