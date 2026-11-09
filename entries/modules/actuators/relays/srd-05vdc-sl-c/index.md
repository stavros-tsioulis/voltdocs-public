## Overview

The SRD-05VDC-SL-C is a sealed, through-hole Songle relay. Its 5 V DC coil operates one changeover contact: COM rests on NC and transfers to NO when the coil is energized. This page describes the bare relay, not the input pins or driver circuit on a relay module.

## Quick reference

| Parameter | Value |
|---|---|
| Contact form | SPDT / 1 Form C |
| Coil | 5 V DC, 70 Ω ±10%, 0.36 W (L version) |
| Nominal coil current | 71.4 mA |
| Pickup / dropout | At most 75% / at least 10% of rated coil voltage, at 20 °C |
| Contact ratings | SRD family offers 7 A, 10 A, and 15 A versions at 250 VAC; use the rating marked on the actual relay |
| Package | Five through-hole terminals; up to 19.2 × 15.6 × 15.8 mm |

The model suffix matters: **05VDC** selects the coil voltage, **S** indicates a sealed construction, **L** the 0.36 W coil, and **C** the changeover contact. Other coil voltages and contact forms in the SRD family are distinct parts.

## Terminals and contact state

| Terminal | With coil off | With coil on |
|---|---|---|
| COIL A / COIL B | No polarity on the bare coil | Apply 5 V across the pair |
| COM | Connected to NC | Connected to NO |
| NC | Connected to COM | Open from COM |
| NO | Open from COM | Connected to COM |

The three-terminal end has the coil terminals with COM between them; NC and NO are at the opposite end. Check the bottom-view drawing and continuity on the actual part before making a PCB footprint. The pinout here names functions and does not assign manufacturer pin numbers.

## Driving the coil

Use a transistor or suitable relay driver powered from a 5 V supply capable of about 72 mA per coil. A microcontroller output should drive the transistor input, not supply coil current directly. Put a flyback diode across the **bare** DC coil, with its cathode toward the positive supply. A preassembled relay board may already include this diode and may have a different input polarity.

## Load and safety notes

- The published SRD family sheet lists multiple contact-current versions. Read the markings and approval ratings of the exact relay before applying a load; inductive and lamp loads need their own derating.
- The family sheet specifies 1500 VAC for one minute between coil and contacts and 1000 VAC for one minute across open contacts. These test values do not replace PCB spacing and enclosure requirements.
- Contact ratings do not state the available current from the 5 V coil supply.

## Sources

- [Songle SRD series datasheet](https://oldshop.soldered.com/productdata/2015/05/Soldered_SRD-05VDC-SL-C_datasheet.pdf), ordering code, coil table, contact data, and bottom-view drawings.
