## Overview

The Kingbright **L-59EGW** combines a red and a green LED in one white-diffused 5 mm package. It has **three leads**, with a shared cathode. Drive either color separately or both together for a mixed color; each anode requires its own current-limiting resistor.

## Quick reference

| Parameter | Red | Green |
|---|---:|---:|
| Dominant wavelength at 20 mA | 617 nm typical | 568 nm typical |
| Forward voltage at 20 mA | 2.0 V typical, 2.5 V maximum | 2.2 V typical, 2.5 V maximum |
| Luminous intensity at 20 mA | 30 mcd minimum, 60 mcd typical | 20 mcd minimum, 60 mcd typical |
| Maximum DC forward current at 25 °C | 30 mA | 25 mA |
| Maximum reverse voltage | 5 V | 5 V |

The viewing angle is 30°. The operating temperature range is −40 °C to +85 °C. Maximum ratings are limits, not recommended continuous operating points.

## Pinout and wiring

| Lead | Connection |
|---|---|
| 1 | Red anode |
| 2 | Common cathode |
| 3 | Green anode |

The numbered lead order and polarity are shown in the manufacturer's package drawing. Connect lead 2 to the return. Connect each anode to its drive source through a **separate series resistor**. For example, on a 5 V rail with 10 mA target current, using typical forward voltages gives roughly 300 Ω for red and 280 Ω for green; 330 Ω on each channel is a common starting value. Recalculate for supply and device tolerances and check the drive pin's current limit. A single shared cathode resistor makes brightness depend on which colors are on.

## Mounting notes

The leads are spaced 2.54 mm apart in the drawing. Verify orientation before soldering, particularly if the leads have been trimmed.

## Source

- [Kingbright L-59EGW datasheet, V.32A](https://www.kingbright.com/attachments/file/psearch/000/00/00/L-59EGW%28Ver.32A%29.pdf).
