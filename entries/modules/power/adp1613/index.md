## Overview

The **ADP1613** (ADP1613ARMZ-R7) is a step-up (boost) DC-DC converter IC manufactured by Analog Devices. Packaged in a subminiature **8-lead MSOP enclosure**, it integrates a **2.0A power switch** to deliver output voltages up to **$20\text{ Volts}$** from a single $2.5\text{V} \dots 5.5\text{V}$ DC supply or 5V USB power rail.

Operating at a selectable pin-programmable switching frequency of **650 kHz or 1.3 MHz**, the ADP1613 allows tiny surface-mount inductors and ceramic capacitors. It is widely used in LCD bias supplies, sensor rail generation ($12\text{V} / 15\text{V}$ from 3.3V/5V), and portable instrumentation.

## Quick reference

| | |
|---|---|
| **Input Voltage (`VIN`)** | 2.5 V to 5.5 V DC |
| **Output Voltage Range** | Adjustable up to $20.0\text{ V}$ DC |
| **Internal Power Switch** | $2.0\text{ A}$ continuous switch current limit |
| **Switching Frequency** | Pin selectable $650\text{ kHz}$ (`FREQ` = GND) or $1.3\text{ MHz}$ (`FREQ` = VIN) |
| **Feedback Reference Voltage** | $1.235\text{ V}$ reference |
| **Quiescent Current** | $2.2\text{ mA}$ operating ($< 1\ \mu\text{A}$ in shutdown) |
| **Package** | 8-lead MSOP |

## Pinout (MSOP-8 Package)

```pinout
ic
```

```
             ┌───┴───┐
        COMP 1│ 1   8 │ SS (Soft Start)
          FB 2│       │ 7 FREQ (Frequency Select)
          EN 3│ADP1613│ 6 VIN (+2.5V to +5.5V)
         GND 4│       │ 5 SW (Switch Output 20V)
             └───────┘
```

| Pin | Name | Type | Description |
|---|---|---|---|
| 1 | `COMP` | Input | Compensation network input (connect a series RC network to GND) |
| 2 | `FB` | Input | Feedback Voltage Sense Input ($1.235\text{V}$ reference to GND) |
| 3 | `EN` | Input | Active-HIGH Enable Input (High = Enable; Low = Shutdown $< 1\mu\text{A}$) |
| 4 | `GND` | Power | Ground Reference (0 V) |
| 5 | `SW` | Output | Internal 2.0A Power Switch Drain Output |
| 6 | `VIN` | Power | Main supply input (+2.5 V to +5.5 V); bypass to GND near the IC |
| 7 | `FREQ` | Input | Frequency Select (GND = 650 kHz; VIN = 1.3 MHz) |
| 8 | `SS` | Input | Soft-start timing capacitor input; capacitor to GND slows output rise |

See the [Analog Devices ADP1613 pin function table](https://www.analog.com/media/en/technical-documentation/data-sheets/ADP1612_1613.pdf) for the MSOP-8 pin order.

## Output Voltage Formula

$$ V_{OUT} = 1.235\text{V} \times \left(1 + \frac{R_1}{R_2}\right) $$

Where $R_1$ is connected between $V_{OUT}$ and `FB`, and $R_2$ is connected between `FB` and `GND`.

## Common mistakes

- **Frequency selection:** Pin 7 defaults to 650 kHz if left floating. Tie `FREQ` to GND for a defined 650 kHz setting or to `VIN` for 1.3 MHz.
- **Operating without low-ESR ceramic input/output capacitors:** Use $10\ \mu\text{F} \dots 22\ \mu\text{F}$ X5R or X7R ceramic capacitors directly at the `VIN` and `VOUT` pins.

## Notes

- **ADP1613 vs ADP1612:** ADP1613 has a 2.0A switch; ADP1612 is a lower-current 1.4A switch version in the same MSOP-8 footprint.
