## Overview

An **8P8C modular jack** has eight positions and eight mating contacts. It is often called an RJ45 jack in Ethernet products. The jack gives numbered contact positions; it does not assign Ethernet transmit, receive, or power functions on its own. PCB pad positions, shields, LEDs, and any integrated magnetics vary by part.

## Quick reference

| Contact | T568B wire | Cable pair |
|---:|---|---|
| 1 | White/orange | 2 |
| 2 | Orange | 2 |
| 3 | White/green | 3 |
| 4 | Blue | 1 |
| 5 | White/blue | 1 |
| 6 | Green | 3 |
| 7 | White/brown | 4 |
| 8 | Brown | 4 |

T568A swaps the orange and green pair placements. A correctly terminated cable keeps each twisted pair on contacts **1–2, 3–6, 4–5, or 7–8**. Match the selected scheme at both ends for a straight-through patch cable.

## Design and wiring

For a typical 10/100BASE-TX MDI port, contacts 1–2 carry the transmit pair and 3–6 the receive pair; an MDI-X port swaps those directions. Gigabit and faster Ethernet uses all four pairs, and Power over Ethernet can place power on cable pairs. Design around the Ethernet PHY, magnetics, isolation, and PoE circuitry rather than assuming a jack pin is intrinsically a TX, RX, or power pin.

For PCB layout, follow the selected jack's numbered drawing and check whether it includes integrated magnetics, LEDs, or shield tabs. The mating-face contact sequence and PCB footprint views are different. A plain 8P8C jack used for a non-Ethernet application needs its own wiring definition.

## Sources

- [TE Connectivity, RJ45/8P8C modular jack overview](https://www.te.com/en/products/connectors/modular-jacks-plugs/rj45-connectors.html), connector positions and physical variants.
- [Fluke Networks, T568A versus T568B](https://www.flukenetworks.com/knowledge-base/application-or-standards-articles-copper/differences-between-wiring-codes-t568a-vs), cable pair placement.
- [Microchip KSZ8061 PHY data sheet](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/KSZ8061RNB-RND-10BASE-T-100BASE-TX-PHY-00002197F.pdf), 10/100 MDI and MDI-X assignments.
