## Overview

The **SS12D00** is a small three-terminal, two-position slide-switch format. Its center contact is common and is connected to one outer contact in each slider position. Products with this marking are sold by multiple manufacturers, so the footprint, actuator direction, and electrical rating require an exact product drawing.

## Quick reference

| Contact | Function |
|---|---|
| Outer A | First throw |
| Center | Common |
| Outer B | Second throw |

## Wiring and layout

Use the center contact and one outer contact for a simple ON/OFF input, leaving the other outer contact unused; use both throws when selecting between two signals. Verify actual continuity in each position before soldering, because a top-view actuator direction can appear reversed in the PCB-bottom view. Provide pull-up or pull-down bias for logic and debounce if transitions matter.

Shouhan lists SS12D00 as a three-pin, two-position 1P2T right-angle slide switch. Use the selected supplier's drawing for pad spacing, body height, ratings, and soldering limits; these are not guaranteed by the short family name.

## Sources

- [Shouhan SS12D00 manufacturer product page](https://www.sohantech.com/slide-switch-ss12d00-dip-switch-3-pin-2-position-right-angle-product/), 1P2T circuit and mechanical format.
