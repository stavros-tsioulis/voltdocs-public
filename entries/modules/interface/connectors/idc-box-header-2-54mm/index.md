## Overview

A **2.54 mm shrouded IDC box header** is a double-row PCB header intended to mate with a keyed ribbon-cable socket. The shroud and polarization notch help control insertion orientation. Manufacturers offer different position counts, tail lengths, mounting orientations, and plating. The header is a passive interconnect; **no signal assignment follows from its shape alone**.

## Quick reference

| Feature | Typical description |
|---|---|
| Contact grid | Two rows at 2.54 mm pitch |
| Mating half | Matching IDC ribbon-cable socket with suitable polarization |
| Mounting | Through-hole vertical or right-angle; some series offer surface mount |
| Position count | Depends on the ordered part, commonly 10 contacts or more |
| Electrical role | Defined by the host interface, not by the header |

## Selection and wiring

Choose the exact position count, polarizing geometry, mating socket, and cable exit direction together. Check the manufacturer's dimensioned drawing for pin 1, PCB drill or pad pattern, notch orientation, and any blocked-key position. A cable socket's view is not interchangeable with the board footprint view. Keep the ribbon cable's marked conductor 1 aligned to the intended pin 1 at both ends.

Headers of this shape are used for programming, debug, and general ribbon-cable links, but their pin maps differ. For example, an AVR ISP header, a JTAG header, and a custom control cable may use the same physical 2×5 shell with incompatible power and signal assignments. Apply the pinout of the specific **interface and board** before wiring. An Arm 10-pin Cortex Debug connector is typically a **1.27 mm** pitch connector; it is not interchangeable with a 2.54 mm header.

Contact current rating and insulation voltage are part-specific. Use the ordered connector and cable datasheets rather than a generic rating for the whole family.

## Sources

- [Samtec TST 2.54 mm shrouded header series](https://www.samtec.com/products/tst), pitch, mounting and configuration options.
- [Samtec IDC systems guide](https://suddendocs.samtec.com/ebrochures/samtec_flexstackingguide.pdf), mating IDC cable families.
- [Arm Cortex Debug Connector documentation](https://documentation-service.arm.com/static/5fce6c49e167456a35b36af1), distinction between physical connector and debug signal map.
