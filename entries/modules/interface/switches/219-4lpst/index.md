## Overview

The **CTS 219-4LPST** is a four-section, low-profile **surface-mount** DIP switch. Each slider independently closes one SPST contact pair in the ON position. The “LP” code denotes a flush, low-profile actuator; the “T” code denotes a top tape seal. It has gull-wing SMT terminals, despite the generic term “DIP switch.”

## Quick reference

| Parameter | Value |
|---|---|
| Switch sections | Four independent SPST contacts |
| Mounting | SMT gull-wing |
| Contact pitch | 2.54 mm |
| Switching life condition | 2,000 cycles at 100 mA / 20 V DC or dry circuit per CTS data |
| Operating temperature | −55 to +85 °C |

## Wiring and layout

Wire each section as an independent normally-open switch: **SW1-A to SW1-B**, through **SW4-A to SW4-B**. Use a pull-up or pull-down to read each configuration bit. A slider at ON closes only its own pair; the four sections are not internally commoned. The pin diagram uses functional pair labels because the CTS family drawing shows section order and pad geometry rather than a universal numbered package view. Verify pad numbering and orientation in the exact PCB footprint before layout.

Keep the switch within its signal-level rating. The family data distinguish switching duty from non-switching voltage/current limits, so do not interpret the higher static figures as permission to interrupt that load. Follow CTS reflow and tape-seal handling guidance.

## Sources

- [CTS 219-series manufacturer datasheet](https://www.ctscorp.com/Files/DataSheets/Switches/DIP-Switches/CTS-Switches-DIP-219-Series-Datasheet.pdf), ordering code, electrical ratings, and SMT pad drawing.
