## Overview

The **SP0503BAHT** is a Littelfuse SP05-family **three-channel unidirectional TVS array** in a **four-pin SOT-143** package. Three signal pins share a common ground return. The older unsuffixed part name and the current **SP0503BAHTG** lead-free ordering code refer to this three-channel package family; check the ordered suffix and marking before assembly.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Protected channels | 3 | One common ground pin |
| Reverse standoff voltage | 5.5 V max | $I_R \leq 1$ µA |
| Reverse leakage | 1 nA typ; 100 nA max | 5.0 V, 25 °C |
| Positive signal clamp | 6.0–8.5 V | 1 mA, 25 °C |
| Negative signal clamp | −1.2 to −0.4 V | 10 mA, 25 °C |
| Capacitance | 30 pF typ | 2.5 V, 1 MHz |
| Peak pulse current | 3 A | 8/20 µs pulse |
| Peak pulse power | 25 W | 8/20 µs pulse |

## Pin configuration

```pinout
ic
```

| Pin | Function | Connection |
|---|---|---|
| 1 | Common anode / GND | Short, low-inductance ground return |
| 2 | CH1 | First protected line |
| 3 | CH2 | Second protected line |
| 4 | CH3 | Third protected line |

This is a **shunt protector**: route each exposed signal to its circuit input and connect the relevant channel pin to that signal near the connector. Connect pin 1 to the ground plane with a short path. The channels do not carry through-path signal current. The **30 pF typical** capacitance can matter on high-speed interfaces; the manufacturer's listed application includes USB 1.1, so check an interface's capacitance budget before using it for faster data rates.

## Common mistakes

- **Using the draft six-pin layout.** SP0503BAHT has four pins and three protected channels.
- **Treating it as four independent lines.** Pin 1 is the shared return, not a fourth signal channel.
- **Leaving the common return long or floating.** The ESD current needs a short route to ground.

## Source

- [Littelfuse SP05 series datasheet](https://www.littelfuse.com/assetdocs/littelfuse_tvs_diode_array_sp05_datasheet?assetguid=15a03de1-f0c6-457a-95f1-55d449fdd756) for package, ratings, and current ordering code.
