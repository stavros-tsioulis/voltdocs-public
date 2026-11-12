## Overview

The **Standex Electronics DIP05-1A72-12L** is a low-profile, through-hole reed relay with a **5 V coil** and one **normally open (Form A)** dry contact. Its **pinout 12** uses eight physical pins in a DIP-style footprint. Two pins are joined at each end of the coil and two at each side of the contact; the duplicate pins are electrical equivalents, not extra poles. The `L` version is the standard coil option without an internal suppression diode.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Coil voltage | 5 V nominal; 7.5 V maximum | 1A/72/pinout-12 series row |
| Coil resistance | 500 Ω typical ±10% | At 20 °C |
| Nominal coil current and power | 10 mA; 50 mW | At 5 V |
| Pull-in / drop-out voltage | 3.5 V maximum / 0.75 V minimum | At 20 °C |
| Contact form | SPST normally open | Closes when coil is energized |
| Switching limits | 10 W, 200 V, 0.5 A maximum | Respect all three limits together |
| Carry current | 1.0 A maximum | Through already-closed contact |
| Operate / release time | 0.5 ms / 0.1 ms maximum | Manufacturer test conditions |
| Operating temperature | −20 to +70 °C | Series rating |
| Low-profile body | About 19.3 × 6.5 × 5.1 mm | Length × width × height |

## Pinout and drive

The pin numbers below follow Standex's **top-view pinout 12** drawing. **Pins 1 and 14** are the same contact node; **7 and 8** are the other contact node. **Pins 2 and 13** join one coil end; **6 and 9** join the other. The coil has no built-in diode in this `L` option, so use an external flyback path when driven by a transistor. A flyback diode can slow release; choose suppression to suit the switching application.

Use the contact in series with the signal or load. The **0.5 A switching** limit governs making or breaking current; the **1.0 A carry** limit applies after the contact is closed. Also keep the switched voltage and power below their limits. Inductive and capacitive loads can create damaging surges, so add protection as required. Do not interchange this footprint with a different Standex pinout code or with other reed-relay brands based only on the DIP shape.

## Sources

- [Standex DIP series reed-relay datasheet](https://standexdetect.com/wp-content/uploads/sites/2/2025/09/datasheet-reed-relay-series-dip.pdf), 1A/72/05 coil row, contact limits, option codes, and top-view pinout 12.
- [Standex part listing](https://standexelectronics.com/parametric/), exact order code and standard option.
