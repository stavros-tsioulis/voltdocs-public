## Overview

This entry covers the **10 A red Littelfuse 287-series ATOF blade fuse** (`0287010` with a packaging suffix). ATOF is a standard automotive blade format for low-voltage circuits and replaces Littelfuse's obsolete 257-series ATO fuse of the same rating. The two blades are nonpolarized; the fuse is a one-time part.

## Quick reference

| Parameter | Value |
|---|---|
| Rated current | 10 A |
| Rated voltage | 32 V DC |
| Interrupting rating | 1,000 A at 32 V DC |
| Housing color | Red, with 10 A marking |
| Typical cold resistance | 7.70 mΩ |
| Typical voltage drop | 109 mV in the datasheet's 1 mm² cable test setup |
| Typical melting I²t | 115 A²s |
| Dimensions | 19.1 mm wide and 18.8 mm overall height; see outline for tolerances |

## Behavior and installation

Push both blades fully into a compatible ATO/ATOF holder **in series** with the circuit. Size the holder, contacts, and wiring for the load and installation temperature. Littelfuse's time-current table gives a 0.75–600 s opening window at 135% of rating (13.5 A), and 0.15–5 s at 200% (20 A). The fuse does not open immediately at a small overload. The datasheet's typical derating table allows less sustained current as ambient temperature rises: for the 10 A part, it shows 10 A at 20 °C and 7 A at 85 °C in its test setup.

If it opens, find the fault before replacement. Use the correct 10 A rating, blade format, voltage rating, and breaking capacity. Do not substitute a larger fuse merely to stop repeated blowing. The **32 V DC** rating is not an AC or high-voltage DC rating; check system voltage and available fault current before use.

## Source

- [Littelfuse ATOF 287-series datasheet](https://www.littelfuse.com/assetdocs/littelfuse-datasheet-287-atof?assetguid=43dcdce8-8ca2-426f-8998-7e566f048d40), `0287010._` rating row, time-current limits, dimensions, and derating table.
