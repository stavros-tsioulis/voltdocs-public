## Overview

The **Omron G2R-1 DC5** is a standard, single-pole changeover (**SPDT**) PCB power relay with a 5 V DC coil. Its five terminals comprise two coil ends, a common contact, a normally closed contact and a normally open contact. This entry describes the standard flux-protected G2R-1, not the sealed `G2R-14`, high-sensitivity `G2R-1-H`, or normally-open-only `G2R-1A` variants. Similar-looking relays from other families require their own footprint and rating checks.

## Quick reference

| Parameter | Value |
|---|---:|
| Rated coil voltage | 5 V DC |
| Coil current | 106 mA at 5 V, 23 °C |
| Coil resistance | 47 Ω at 23 °C, ±10% |
| Coil power | About 0.53 W |
| Must-operate voltage | At most 70% of rated voltage, at 23 °C |
| Resistive contact rating | 10 A at 250 V AC or 10 A at 30 V DC |
| Inductive contact rating | 7.5 A at 250 V AC or 5 A at 30 V DC under stated test conditions |

The case is approximately 29 × 13 × 25.5 mm maximum. Contact ratings are for the stated load and test conditions; a load with high inrush or arcing needs separate evaluation.

## Terminal arrangement

```pinout
ic
```

These terminal numbers follow Omron's **bottom-view** drawing. A view from the PCB component side is mirrored relative to that drawing.

| Terminal | Function | Coil de-energized state |
|---|---|---|
| 1, 5 | Coil ends | Apply 5 V DC across them; no coil polarity |
| 4 | Common (`COM`) | Connected to terminal 2 |
| 2 | Normally closed (`NC`) | Connected to terminal 4 |
| 3 | Normally open (`NO`) | Open from terminal 4 |

Applying coil voltage transfers common terminal 4 from NC terminal 2 to NO terminal 3. The coil and contact circuits are isolated; the 10 A contact rating does not describe coil-drive current.

## Drive and wiring

The 106 mA coil calls for a transistor or relay driver when controlled by a microcontroller. For a low-side DC driver, connect one coil end to +5 V, the other to the transistor, and the transistor return to ground. Place a flyback diode across the coil with its cathode on the +5 V side. Confirm the diode direction before energizing the circuit.

```text
+5 V ─── coil pin 1     coil pin 5 ─── transistor ─── ground
                   └── flyback diode across coil ──┘
Load source ─── COM 4; use NC 2 or NO 3 for the desired default state
```

> [!WARNING]
> Treat mains circuits as hazardous: use suitable PCB spacing, protective enclosure and upstream protection. Do not assume a nominal 10 A rating covers a motor, lamp or capacitive load with high inrush. Consult the application-specific contact rating and switching-life curves.

## Source

- [Omron G2R PCB power relay datasheet](https://files.omron.eu/downloads/latest/datasheet/en/k013_g2r_pcb_power_relay_datasheet_en.pdf)
