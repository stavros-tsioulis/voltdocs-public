## Overview

The **Panasonic TQ2-5V** is a ten-terminal, single-side-stable, **polarized** signal relay with two changeover contact sets (2 Form C, DPDT). The relay returns to its normal contact state when the 5 V coil is off. This entry is for the standard TQ2-5V; latching TQ2-L-5V and other manufacturers' similarly sized relays have different coil behavior or footprints.

## Quick reference

| Parameter | TQ2-5V value |
|---|---:|
| Rated coil voltage | 5 V DC |
| Coil resistance | 178 Ω ±10% at 20 °C |
| Rated coil current | 28.1 mA at 20 °C |
| Coil power | 140 mW |
| Resistive contact rating | 1 A at 30 V DC; 0.5 A at 125 V AC |
| Operate / release time | 3 ms maximum each, initial conditions |
| Operating temperature | −40 to +70 °C |
| Weight | About 1.5 g |

Panasonic recommends operating the coil within **±5% of its rated 5 V** for reliable application behavior. Its 75%-of-rated pickup figure is an initial test limit, not a recommended lower operating supply.

## Terminal arrangement

```pinout
ic
```

The table follows Panasonic's **bottom-view schematic**. Looking down on a mounted part reverses the view. This relay is polarized: pin 1 is coil **+**, and pin 10 is coil **−**.

| Pin | Function | Coil off |
|---|---|---|
| 1 | Coil + | Supply input |
| 10 | Coil − | Coil return |
| 3 | Pole A common | Connected to pin 2 |
| 2 | Pole A normally closed | Connected to pin 3 |
| 4 | Pole A normally open | Open from pin 3 |
| 8 | Pole B common | Connected to pin 9 |
| 9 | Pole B normally closed | Connected to pin 8 |
| 7 | Pole B normally open | Open from pin 8 |
| 5, 6 | No internal connection | Leave unused |

With the coil energized, pin 3 transfers from 2 to 4, and pin 8 transfers from 9 to 7. The contacts are break-before-make.

## Drive and load selection

A 28.1 mA coil can be switched by a suitably rated transistor or driver. Apply +5 V to pin 1 and switch pin 10 to ground; keep the polarity shown by Panasonic. A flyback diode across the coil, cathode at pin 1, protects a low-side transistor but can increase release time. Use the load-specific rating rather than the 1 A figure for inductive or high-inrush circuits.

```text
+5 V ─── pin 1 COIL+       pin 10 COIL− ─── driver ─── ground
Load source ─── COM 3 or 8; use the corresponding NC or NO terminal
```

> [!WARNING]
> The 1 A at 30 V DC and 0.5 A at 125 V AC ratings are for resistive loads. AC load use and life depend on the actual circuit; Panasonic directs users to consult its application information. Keep coil, signal, and any hazardous-load wiring separated appropriately.

## Sources

- [Panasonic TQ2-5V product specifications](https://na.industrial.panasonic.com/products/relays-contactors/mechanical-signal-relays/lineup/signal-relays/series/119572/model/119940)
- [Panasonic TQ relay catalog, coil data and bottom-view schematic](https://industry.panasonic.com/ac/cdn/e/control/relay/signal/catalog/mech_eng_tq.pdf)
