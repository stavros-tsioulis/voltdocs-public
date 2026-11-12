## Overview

The **JR/Futaba RC servo connection** uses three contacts on approximately 2.54 mm centers: ground at one end, servo supply in the middle, and a control signal at the other end. Common servo leads terminate in a female housing. Futaba-style housings add a polarizing tab that differs from a JR-style housing, so check physical mating before forcing a plug.

## Quick reference

| Position across the three contacts | Function | Common wire colors |
|---|---|---|
| End 1 | GND, supply and signal return | Black or brown |
| Center | V+, servo supply | Red |
| End 2 | SIGNAL, control-pulse input | White, yellow, orange, or blue |

The pinout diagram uses **illustrative numbers** for this end-to-end order. There is no universal numbered PCB footprint for every JR/Futaba housing; identify ground and signal from the actual lead and controller markings. Color conventions help but are not proof of polarity.

## Design and wiring

Share the signal reference ground between the servo and controller. Size the supply for the servo's specified operating voltage and startup or stall current; a controller signal pin is not a servo power source. The control line carries timed pulses and its acceptable logic level depends on the particular servo.

Verify all three wires before power-up, especially with extension cables or housings assembled from loose contacts. Reversing V+ and ground can damage the servo.

## Sources

- [Pololu, electrical characteristics and servo control interface](https://www.pololu.com/blog/16/electrical-characteristics-of-servos-and-introduction-to-the-servo-control-interface), contact order, common colors, and JR/Futaba housing difference.
- [Pololu, servo connection and pinout](https://www.pololu.com/docs/0J60/7.1), ground/power/signal function order.
