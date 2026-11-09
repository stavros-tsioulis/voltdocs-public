## Overview

DF13 is Hirose’s 1.25 mm miniature crimp wire-to-board family. It includes single-row and double-row socket housings and matching through-hole or SMT headers. The connector is often used for compact control or sensor harnesses, but the electrical signal assignment belongs to the device, not the DF13 series.

## Quick reference

| Parameter | Series information |
|---|---|
| Pitch | 1.25 mm |
| Contact count | Multiple counts, including 2–15 single-row and 10/20/30/40 double-row catalog variants |
| Current and voltage | Hirose series overview lists 1 or 2.5 A variants and 150 V AC/DC; check the exact part |
| Contacts | DF13 crimp contact versions cover different wire-size and plating options |

## Selecting and wiring a pair

Identify the header’s full DF13 part number, orientation, row count, and contact finish before ordering its mating socket and crimp contacts. The catalog distinguishes 26–30 AWG and 30–32 AWG contact versions; choose the one specified for the actual wire. Check the header’s pin-1 mark and the socket’s cavity view before assigning wires.

A DF13 connector on a flight controller is not a standard UART, GPS, or power pinout. Use the controller’s port documentation, verify the harness from the mating face, and test continuity before connecting a peripheral. A 1.25 mm JST GH or Molex PicoBlade part is not a DF13 mate.

## Common mistakes

- Assuming all 1.25 mm micro connectors mate.
- Mirroring a double-row pin order when reading the cable end.
- Using the current rating of a different DF13 contact or wire size.

## Sources

- [Hirose DF13 series overview](https://www.hirose.com/product/series/DF13)
- [Hirose DF13 catalog example](https://www.hirose.com/en/product/document?clcode=CL0536-0152-0-25&documentid=en_DF13_CAT&documenttype=Catalog&lang=en&productname=DF13-3P-1.25DS%2825%29&series=DF13)
