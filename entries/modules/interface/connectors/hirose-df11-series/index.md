## Overview

DF11 is Hirose’s 2.0 mm pitch double-row crimp connector family. The wire-to-board version combines a crimp socket, loose contacts, and a matching vertical or right-angle header. Hirose also offers in-line wire-to-wire and board-to-board variants. A DF11 shell does not define the signals on a flight-controller port.

## Quick reference

| Parameter | Series information |
|---|---|
| Pitch and rows | 2.0 mm, double row |
| Contact counts | 4–40 in the published series overview |
| Wire size | AWG 22–30, depending on contact |
| Current and voltage | Hirose lists 0.5–2 A and 100/250 V AC across variants; check the exact part |

## Selecting and wiring a pair

Choose the circuit count and connection form, then use the DF11 catalog mating table to pair the socket housing, crimp contact, and header. Check the contact plating and wire-size range, as well as the header’s mounting orientation. Hirose’s housing ribs and lock features prevent incorrect insertion only when the intended mating parts are used.

For a Pixhawk-style harness, obtain the *board’s* port pinout separately. Read the Hirose contact-number mark and the board drawing from their specified views; double-row numbering is easy to mirror when working from the cable side. Crimp and inspect each terminal, confirm retention, and continuity-test the assembled lead.

## Common mistakes

- Treating DF11 and DF13 as interchangeable because both are Hirose crimp connectors.
- Copying a telemetry or GPS pinout to an unrelated DF11 cable.
- Choosing a terminal without matching wire gauge and plating.

## Sources

- [Hirose DF11 series catalog](https://www.hirose.com/product/series/catalogdownload?category=DF11)
- [Hirose DF11 series overview](https://www.hirose.com/product/series/DF11?lang=en)
