## Overview

The **Grayhill 61A16-060** is a 16-position absolute optical rotary encoder. Unlike a two-phase incremental encoder, it reports a code for the selected detent position through four output bits. It operates from a 5 V DC supply and terminates in a cable with a Molex connector. The earlier draft identifier “61A22-01-1-02N” does not appear in Grayhill's published 61A catalog; this entry uses a manufacturer-listed part number.

## Quick reference

| Cable contact | Function |
|---:|---|
| 1 | Ground |
| 2 | B4, most significant code bit |
| 3 | B3 |
| 4 | B2 |
| 5 | B1, least significant bit of the four-bit code |
| 6 | B0, series provision not used in the 16-position code table |
| 7 | +5 V DC supply |

Grayhill's 16-position truth table uses **B1–B4**. The output pattern for each detent is given in the manufacturer table and is not a conventional A/B quadrature waveform.

## Design and wiring

Supply 5 V within the datasheet tolerance and allow for up to 85 mA supply current. Grayhill's circuit diagram calls for external 4.7 kΩ pull-up resistors on the output bits. Read the four-bit code as a position value and use the truth table to map it to detent number. Avoid loading an output beyond the stated 5 mA per channel.

The 61A series also has 8- and 32-position versions with different bit counts. Use the complete 61A16-060 drawing for shaft, cable, mating connector, and mounting geometry. The datasheet labels the cable connector as Molex 14-56-2074; confirm mating orientation and contact numbers before making a harness.

## Sources

- [Grayhill 61A series product listing](https://grayhill.com/products/rotational-controls/optical-encoders/61a/), listed 61A16-060 configuration.
- [Grayhill 61A datasheet](https://grayhill.com/wp-content/uploads/media/61a-datasheet.pdf), cable contacts, logic table, and electrical limits.
