## Overview

JST SH is a 1.0 mm crimp wire-to-board with smt board headers connector family. It is a mechanical and electrical interconnect, not a defined signal interface. The number of contacts and what each wire carries depend on the selected parts and the device wiring.

## Quick reference

| Parameter | Series information |
|---|---|
| Pitch | 1.0 mm |
| Connection | Crimp wire-to-board with SMT board headers |
| JST rating | 1 A at AWG 28; 50 V AC/DC |
| Wire size | AWG 32–28 |
| Example parts | SHR-04V-S four-circuit housing with a matching SH-series SMT header |

The current rating applies under the manufacturer's stated wire and test conditions. Derate for smaller wire and check the exact part datasheet, cable, PCB copper, and ambient temperature before carrying power.

## Choosing mating parts

Select the required circuit count first. Then use the JST series drawing to pair a housing with its listed crimp contact and matching header. Check entry direction, latch or key geometry, and mounting footprint. Pitch alone does not identify a mate. The connector family does not assign VCC, ground, or I2C signals. A four-position SH harness is only Qwiic/STEMMA QT compatible when its wiring follows that ecosystem.

## Wiring and assembly

Very compact board interconnects. Four-circuit SH parts are used by Qwiic and STEMMA QT I2C harnesses. Put the correct crimp contact on each wire with a tool and process suitable for that terminal and wire gauge. Check conductor and insulation crimps, then insert each contact fully until retained. Read the header and housing drawings for cavity numbering and viewing direction before assigning signals. Verify continuity and polarity on the finished harness before applying power.

## Common mistakes

- Copying a pinout from another product that happens to use the same connector.
- Choosing a housing by pitch and contact count without checking the matching header and terminal series.
- Applying the maximum current rating with thinner wire or an undersized PCB trace.
- Pulling on wires to disconnect the plug instead of gripping its housing.

## Source

- [JST SH series datasheet](https://www.jst.com/wp-content/uploads/2025/06/eSH.pdf)
