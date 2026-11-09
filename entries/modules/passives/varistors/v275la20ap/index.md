## Overview

The Littelfuse V275LA20AP is a nonpolarized, 14 mm radial metal-oxide varistor (MOV) for limiting short overvoltage transients. Its **275 V AC** rating is the maximum continuous RMS voltage across the part, not its clamping voltage.

## Quick reference

| Parameter | Rating |
|---|---|
| Maximum continuous voltage | 275 V AC RMS or 369 V DC |
| Varistor voltage | 387–473 V at 1 mA DC |
| Maximum clamping voltage | 710 V at 50 A, 8/20 µs |
| Disc diameter | 14 mm |

## Terminals

The two radial leads are interchangeable. Connect the MOV **across** the conductors to be protected, within its continuous voltage rating. It is not a series current-limiting component.

## Specifications

| Parameter | Value | Conditions |
|---|---:|---|
| Single-pulse energy | 75 J | 10/1000 µs current waveform |
| Peak pulse current | 4,500 A | 8/20 µs current waveform |
| Typical capacitance | 450 pF | 1 MHz |
| Operating ambient temperature | −55 to +85 °C | LA series |

## Usage

Select the continuous voltage for the normal supply and the clamping and surge ratings for the transient environment. Provide appropriate upstream or thermal fault protection as required by the equipment design. Consult the datasheet derating and pulse-repetition curves.

## Common mistakes

- **275 V AC** is a continuous RMS rating, not a 275 V clamp level.
- Other LA-series part numbers can have different voltage, energy, clamping and package ratings. Match the full specifications before substitution.
- The 4,500 A and 75 J ratings apply to different pulse waveforms; neither is a continuous limit.

## Source

- [Littelfuse LA series datasheet](https://www.littelfuse.com/assetdocs/littelfuse_varistor_la_datasheet.pdf?assetguid=f7c547ce-c2fa-4789-86cc-ec39a5060afb)
