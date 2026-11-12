## Overview

The Cree LED **C503B-RAN-CA0B0AA1** is a clear 5 mm red through-hole LED with a narrow 15° viewing angle. The `RAN` package has **no lead standoff**. Cree's order-code table specifies a 12,000–23,500 mcd luminous-intensity range at 20 mA for this code. Its bins affect the actual brightness of shipped parts.

## Quick reference

| Parameter | Value |
|---|---|
| Dominant wavelength | 618–630 nm; 624 nm typical at 20 mA for the red family |
| Luminous intensity for this order code | 12,000–23,500 mcd at 20 mA |
| Forward voltage | 2.1 V typical, 2.6 V maximum at 20 mA |
| Viewing angle | 15° full angle at half intensity |
| Recommended drive-current range for long-term performance | 10–30 mA, per Cree LED |
| Absolute maximum continuous forward current | 50 mA at 25 °C |
| Maximum reverse voltage | 5 V; continuous reverse bias can damage the LED |
| Operating temperature | −40 °C to +100 °C |

## Wiring and polarity

The mechanical drawing shows the **anode (+)** on the long lead and the **cathode (−)** on the short lead, with 2.54 mm lead spacing. Confirm polarity against the package drawing if the leads have been trimmed. Put a current-limiting resistor in series with the LED.

For a 5 V supply and a 20 mA target, the typical forward voltage suggests `(5 V − 2.1 V) / 0.020 A = 145 Ω`; a 150 Ω resistor gives approximately 19 mA at that typical voltage. Recalculate over supply tolerance and LED voltage spread, and check the source pin's current capacity. The 50 mA absolute maximum is not a normal operating point.

## Mounting and visibility

The no-standoff body may sit close to the PCB; follow Cree's soldering guidance and mechanical drawing when laying out the holes. The narrow beam can appear very bright on-axis. Cree advises against looking directly at an exposed lamp while it is operating.

## Source

- [Cree LED C503B-Rxx/C503B-Axx family datasheet, Rev. 13](https://assets.cree-led.com/a/ds/h/HB-C503B-RAS-RAN-AAS-AAN-RBS-RBN-ABS-ABN-RCS-RCN-ACS-ACN.pdf), including the exact order-code table and RAN mechanical drawing.
