## Overview

The **Omron G5V-2 5 VDC** is an eight-terminal, through-hole signal relay with **two changeover contacts (DPDT)**. This entry describes the standard 5 V coil version, not the lower-current **G5V-2-H1** high-sensitivity version or the single-pole G5V-1.

## Quick reference

| Parameter | Standard 5 V model |
|---|---:|
| Rated coil voltage | 5 V DC |
| Coil resistance | 50 Ω at 23 °C, ±10% |
| Rated coil current | 100 mA |
| Coil power | About 500 mW |
| Must-operate voltage | At most 75% of rated voltage, at 23 °C |
| Resistive contact load | 2 A at 30 V DC, or 0.5 A at 125 V AC |
| Rated carry current | 2 A |

The case is approximately 20.5 × 10.1 × 11.5 mm maximum and weighs about 5 g. The relay is sealed, with bifurcated Ag + Au-alloy contacts.

## Terminal arrangement

```pinout
ic
```

The pin numbers below match Omron's **bottom-view** terminal drawing. Looking at the top of a PCB reverses the view; confirm orientation before laying out the footprint.

| Terminal | Function | Coil de-energized state |
|---|---|---|
| 1, 16 | Coil ends | Apply 5 V DC across them; standard model has no marked polarity |
| 4 | Pole A common | Connected to 6 |
| 6 | Pole A normally closed | Connected to 4 |
| 8 | Pole A normally open | Open from 4 |
| 13 | Pole B common | Connected to 11 |
| 11 | Pole B normally closed | Connected to 13 |
| 9 | Pole B normally open | Open from 13 |

Energizing the coil transfers 4 from 6 to 8 and 13 from 11 to 9. The contact circuit is isolated from the coil circuit; contact ratings apply to the load, not to the coil supply.

## Drive and load selection

A 100 mA coil generally needs a transistor or relay driver rather than a microcontroller GPIO. Put a flyback diode across the coil, with its cathode toward the positive coil supply, when using a DC transistor driver. The diode slows release somewhat; use a suppression method suited to the application if release time matters.

Use the **resistive** contact ratings above only for resistive loads. Motors, solenoids, capacitive inputs and lamps can produce higher make or break stress; consult Omron's switching curves and application guidance for those loads. Provide suitable PCB clearances and protection when switching mains voltage.

## Source

- [Omron G5V-2 datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5v2.pdf)
