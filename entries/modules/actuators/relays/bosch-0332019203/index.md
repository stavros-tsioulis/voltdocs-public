## Overview

Bosch **0 332 019 203** is a five-terminal, 24 V automotive mini relay. Bosch lists it in the **normally open** group, rated **20 A**, with no internal resistor or diode across the coil. Two output blades are both designated **87**. It is not a 12 V SPDT relay and does not provide an 87a normally closed contact.

## Quick reference

| Parameter | Value |
|---|---|
| Coil voltage | 24 V DC |
| Contact action | 30 connects to both 87 terminals when energized; open when de-energized |
| Bosch catalog contact rating | 20 A; select wiring and fuse for the actual load |
| Terminals | 85, 86, 30, 87, 87 |
| Internal coil suppression | None listed |
| Housing | Black mini-relay body with mounting bracket, Bosch photo reference G |

## Terminal functions

| Designation | Function |
|---|---|
| 85, 86 | Ends of the 24 V control coil |
| 30 | Common feed for the normally open power contact |
| 87, 87 | Two duplicate normally open output blades; both receive the switched feed when the coil energizes |

The two 87 blades are outputs of the **same switched contact**, not independent channels. The catalog's diagram for reference G shows the physical blade pattern. Check the embossed numbers on the actual relay and socket; other five-blade relays use the center blade as 87a or have different protection components.

## Wiring and drive

Feed terminal 30 through a fuse sized for the cable and load. Connect the load to an 87 blade, with the load's return connected according to the vehicle circuit. Apply 24 V across 85 and 86 through a switch or suitable coil driver. The catalog lists no internal suppression; add coil suppression appropriate to the driver and release-time requirement. If using an external diode, orient it reverse-biased during normal operation. Check the vehicle's grounding scheme and the relay marking before choosing coil polarity.

The 20 A catalog figure is a relay contact rating, not a blanket rating for every load or for both 87 branches combined. Inrush from motors and lamps can exceed running current; select fusing and wiring accordingly.

## Identification warning

The earlier draft called this a generic 12 V changeover relay. Bosch's part-specific catalog table explicitly identifies **24 V, 20 A, normally open, five terminals**, with **neither** a resistor nor diode. Do not substitute a 12 V coil or connect a load expecting normally closed operation.

## Source

- [Bosch Relays, Fuses and Accessories catalog](https://www.boschautoparts.com/documents/647135/656951/Relays%2C%20Fuses%20and%20Accessories.pdf), mini-relay normally open table and photo/terminal reference G for 0 332 019 203.
