## Overview

The B3F-4000 is an Omron 12 × 12 mm through-hole tactile switch. It is a momentary, normally open contact: pressing the plunger joins its two contact sides; releasing it opens them. The flat plunger is 4.3 mm high. This exact model has silver-plated contacts and no separate ground terminal.

## Quick reference

| Parameter | Specification |
|---|---|
| Contact form | SPST-NO, momentary |
| Resistive-load rating | 1–50 mA at 3–24 V DC |
| Operating force | 1.27 ± 0.49 N |
| Pretravel | 0.30 (+0.20/−0.10) mm |
| Minimum durability | 3,000,000 operations |
| Protection | IP00; not washable |

## Terminals and wiring

| Omron terminal numbers | Connection |
|---|---|
| 1 and 2 | Internally joined contact side A |
| 3 and 4 | Internally joined contact side B |

The two sides are open when released and joined when pressed. Use one terminal from each side as the switch connection. If all four leads are placed on a PCB, account for the permanent connection between 1–2 and between 3–4. Omron's terminal numbers are shown in the datasheet drawing; they are not marked on the switch body.

For a logic input, connect one side to ground and the other to an input with an appropriate pull-up, or reverse the polarity with a pull-down. Debounce the input in hardware or software: the datasheet lists up to 5 ms contact bounce.

## Electrical and mechanical data

| Parameter | Specification |
|---|---|
| Initial contact resistance | 100 mΩ maximum |
| Operating ambient | −25 to +70 °C |
| Body footprint | 12 × 12 mm |
| PCB mounting | Four 1.2 mm nominal plated holes on 12.5 mm × 5.0 mm centers, plus two positioning-boss holes. |
| Contact material | Silver plated |

## Common mistakes

- Treating the four leads as four independent contacts; each same-side pair is already connected internally.
- Using a relay or mains-load rating. The stated contact rating is for low-voltage DC resistive loads.
- Assuming this unsealed IP00 switch can be washed after soldering.
- Substituting a different B3F variant without checking its operating force, height, durability and PCB footprint.

## Source

- [Omron B3F tactile switch datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf)
