## Overview

The **Toshiba TLP3542** is a normally-open (1 Form A) optical **Photo Relay**. A control-side infrared LED operates an isolated bidirectional MOSFET switch. Its low on-resistance suits higher-current switching than a signal PhotoMOS, subject to the package power and temperature limits. Toshiba's product page currently marks the TLP3542 for end of life and points new designs to the TLP3545A; check availability and switching-time differences when selecting a replacement.

## Quick reference

| Parameter | Value | Meaning |
|---|---:|---|
| Recommended load supply | Up to 48 V | Design guideline |
| Absolute off-state voltage | 60 V | Stress limit |
| Recommended LED current | 10–20 mA | Control input |
| Maximum on-state current | 2.5 A | Absolute limit at 25 °C |
| Maximum on-resistance | 0.1 Ω | At 2 A, LED 10 mA, 10 ms test |
| Maximum output dissipation | 625 mW | At 25 °C |
| Input-output isolation | 2500 Vrms | 60 s test |

Above 40 °C, Toshiba derates the on-state current by **22 mA per °C** and output dissipation by **7.4 mW per °C**. The recommended operating temperature ends at 60 °C; the 85 °C absolute maximum is not a normal operating target.

## Pinout

```pinout
ic
```

The diagram follows the datasheet's **top view**. The six-position DIP outline has **five fitted leads**: position 5 is absent, and pin 3 is internally unconnected.

| Pin | Function |
|---|---|
| 1 | Input LED anode |
| 2 | Input LED cathode |
| 3 | No internal connection; leave unused |
| 4 | MOSFET output drain D1 |
| 6 | MOSFET output drain D2 |

With the LED on, the normally-open path between pins 4 and 6 conducts AC or DC load current. Output terminals are not tied to the input-side ground.

## Drive and load selection

Use a resistor or constant-current driver to keep LED current in Toshiba's recommended **10–20 mA** range. The LED forward voltage is **1.18–1.48 V at 10 mA**, so calculate resistance from the actual control-supply range. The 3 mA trigger figure is a turn-on test threshold, not the recommended drive. Keep reverse LED voltage below 5 V.

```text
Control output ── current-limit resistor ── pin 1 anode
Control return ──────────────────────────── pin 2 cathode
Load supply ── pin 6 D2  TLP3542  pin 4 D1 ── load ── return
```

> [!WARNING]
> At 2.5 A and 0.1 Ω, the output can dissipate **0.625 W**, exactly the listed 25 °C output-dissipation limit. Leave thermal margin and derate for board temperature and continuous use. The Photo Relay does not include load overcurrent protection.

## Sources

- [Toshiba TLP3542 datasheet](https://toshiba.semicon-storage.com/info/TLP3542_datasheet_en_20190624.pdf?did=1284&prodName=TLP3542)
- [Toshiba TLP3542 product status](https://toshiba.semicon-storage.com/us/semiconductor/product/isolators-solid-state-relays/photorelay-mosfet-output/detail.TLP3542.html)
