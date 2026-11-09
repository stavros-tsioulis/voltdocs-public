# DFR0032 Gravity digital buzzer module

## Overview

DFRobot sells its Gravity digital buzzer module as **SKU DFR0032**. Its schematic shows a three-pin PH2.0 connector, a bypass capacitor, an 8050 transistor with input and pull-down resistors, and the sounder. The signal pin controls the transistor; the sounder is powered from the module supply.

## Quick reference

| Parameter | Value |
|---|---|
| Manufacturer SKU | DFR0032 |
| Connector | Three-pin PH2.0, J1 in the schematic |
| Rated supply in wiki | 5 V DC |
| Control | Logic high/low pulses on signal input |
| On-board driver | 8050 transistor, 4.7 kΩ input resistor, 10 kΩ pull-down |

DFRobot's product page also describes 3.3 V controller compatibility. Its wiki lists **5 V DC as the module power supply**, so keep the distinction between the controller's logic level and the module's supply when wiring it.

## Connector pin functions

| J1 schematic pin | Signal | Function |
|---|---|---|
| 1 | S | Logic pulse input through 4.7 kΩ to the transistor base |
| 2 | VCC | Positive module supply and sounder power |
| 3 | GND | Ground return |

These numbers come from the schematic's **J1 pin numbers**. Check the board's printed `S`, `+`, and `−` labels or the keyed cable orientation before wiring a loose connector; the schematic numbering alone does not define the view from every side of the plug.

```text
controller digital output ── S (J1-1)
5 V supply ──────────────── VCC (J1-2)
controller/supply ground ── GND (J1-3)
```

Drive S with pulses to make notes or alerts. A static high or low state may behave differently from a sustained tone, depending on the sounder fitted to a particular module revision; the manufacturer's instructions demonstrate high/low pulse control. Keep the controller and module grounds connected. The on-board transistor means the controller signal does not directly carry the sounder's load current.

## Sources

- [DFRobot DFR0032 wiki and 5 V supply specification](https://wiki.dfrobot.com/dfr0032)
- [DFRobot DFR0032 schematic with J1 numbering and transistor circuit](https://dfimg.dfrobot.com/wiki/17038/DFR0032_digital-buzzer-module_schematics_v1.0.pdf)
- [DFRobot product page](https://www.dfrobot.com/product-84.html)
