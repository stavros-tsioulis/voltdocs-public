## Overview

The **MBI6001N2N** is a transformerless constant-current driver for a series LED string connected to **200–260 V AC mains**. The manufacturer specifies about **16 mA average LED current** and an LED-string voltage up to **140 V** at 220 V AC. It is a 14-pin DIP device; the LED current is a train of pulses whose peak and duty are adjusted by external resistors.

The circuit is **not isolated from mains**. Its LED outputs and control pins must be treated as live. Macroblock's application circuit explicitly has no earth-ground pin.

## Quick reference

| Parameter | Value |
|---|---|
| Part / package | MBI6001N2N, 14-pin DIP |
| Specified AC input | 200–260 V RMS, 220 V nominal |
| Typical average LED current | 16 mA at the datasheet's 220 V test condition |
| LED-string voltage | 2–140 V in the electrical-characteristics table |
| Operating ambient temperature | −20 to +50 °C |
| Absolute maximum AC transient | 400 V; stress rating, not normal operation |

## Pinout (DIP-14, top view)

```text
             ┌───────────────┐
    AC IN~   │ 1          14 │ AC IN~
        PC   │ 2          13 │ NC
      OUT+   │ 3          12 │ V−
        DA   │ 4          11 │ NC
        NC   │ 5          10 │ HV
      OUT−   │ 6           9 │ HV
        NC   │ 7           8 │ HV
             └───────────────┘
```

| Pin | Name | Function |
|---|---|---|
| 1, 14 | `AC IN~` | Two AC mains input terminals. |
| 2 | `PC` | Adjusts peak current with an external resistor to `V−`. |
| 3, 6 | `OUT+`, `OUT−` | LED-string anode and cathode connections. |
| 4 | `DA` | Adjusts duty and average current with an external resistor to `OUT−`. |
| 5, 7, 11, 13 | `NC` | No connection. |
| 8–10 | `HV` | Internal high-voltage pins; retain clearance and prevent contact. |
| 12 | `V−` | Internal low reference for the peak-current network, not protective earth. |

## Application notes

- Use the manufacturer's typical circuit for the mains, LED string, and the `DA`/`PC` resistor networks. `DA` controls average output current, while `PC` adjusts pulse peak current. The datasheet does not give a simple universal resistor-to-current formula.
- The specified 16 mA is conditional. Macroblock notes that output current varies with LED-string voltage and with AC line voltage; a 220 V design cannot be assumed to deliver the same current throughout 200–260 V.
- Verify LED peak-current tolerance as well as average current. The output is pulsed, and the manufacturer recommends LEDs rated for the resulting peak forward current.
- Provide a fully insulated enclosure and suitable mains-rated parts and spacing. There is no safe ground-referenced breadboard connection for this non-isolated circuit.

Source: [Macroblock MBI6001N2N preliminary datasheet](https://www.ic72.com/pdf_file/m/539487.pdf).
