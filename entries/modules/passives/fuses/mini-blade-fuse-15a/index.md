## Overview

The **Littelfuse MINI 297 `0297015`** is a **15 A automotive blade fuse** in the smaller MINI format. Its housing is blue and its two blades are nonpolarized. Package suffixes such as `.U`, `.H`, `.L`, and `.WXNV` select supply format and terminal plating; check the exact ordering code when purchasing. This is a one-time fuse, not a resettable protector.

## Quick reference

| Parameter | Value |
|---|---|
| Rated current | 15 A |
| Rated voltage | 32 V DC |
| Interrupting rating | 1,000 A at 32 V DC |
| Typical cold resistance | 4.58 mΩ |
| Typical voltage drop | 98 mV with the datasheet's 1.5 mm² test cable |
| Typical melting I²t | 308 A²s |
| Body | MINI blade format, about 10.9 mm wide and 3.8 mm thick at the housing |

## Behavior and installation

Push both blades fully into a **MINI-rated fuse holder** in series with the protected circuit. Match the holder, wiring, and fuse to the load and ambient temperature. Littelfuse's time-current table specifies opening within 0.75–600 s at 135% of rating (20.25 A), and within 0.15–5 s at 200% (30 A). Its typical derating table shows a 15 A fuse carrying 13 A continuously at 20 °C and 11 A at 80 °C in the stated test setup; installation conditions can change this.

After it opens, disconnect the supply and find the cause before replacing it. Use the same current rating and MINI format, and check the voltage and interrupting ratings. A standard ATO/ATOF fuse has a different body size. The 32 V **DC** rating does not authorize use on mains AC or higher-voltage DC circuits.

## Source

- [Littelfuse MINI 297 datasheet](https://www.littelfuse.com/assetdocs/littelfuse_datasheet_297_mini32v.pdf?assetguid=42c9dd21-a88e-4328-8e67-2f832444faf1), `0297015._` rating row, time-current limits, outline, and derating table.
