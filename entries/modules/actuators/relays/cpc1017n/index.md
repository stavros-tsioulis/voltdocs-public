## Overview

The **Littelfuse CPC1017N** is a four-pin, normally-open (1 Form A) **OptoMOS** solid-state relay. A control-side LED optically turns on an isolated MOSFET output. It switches low-current AC or DC loads without mechanical contact bounce. Its 4-pin SOP package and 100 mA load rating distinguish it from higher-current devices with similar names.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Blocking voltage | 60 V minimum | Output off |
| Continuous load current | 100 mA RMS AC or DC maximum | At 25 °C, LED current 2 mA |
| On resistance | 16 Ω maximum | LED 1 mA, load 100 mA; measured within 1 s |
| Off-state leakage | 1 µA maximum | 60 V across output |
| LED current to activate | 1 mA maximum | Load 100 mA |
| Input-output isolation | 1500 Vrms | 60 s test |

Continuous load current derates linearly to **80 mA at 85 °C**. The 350 mA peak output rating is for a **10 ms** event only. The 50 mA input-control-current limit is an absolute maximum, not the recommended operating drive.

## Pinout

```pinout
ic
```

| Pin | Function |
|---|---|
| 1 (`A`) | Input LED anode |
| 2 (`K`) | Input LED cathode |
| 3 (`OUTB`) | One side of the isolated output switch |
| 4 (`OUTA`) | Other side of the isolated output switch |

Current from pin 1 to pin 2 turns on the normally-open output between pins 3 and 4. The output is bidirectional for AC/DC switching. Keep load voltage, current and power loss inside the applicable limits.

## Drive and wiring

Provide an input current-limiting resistor or current source. Littelfuse measures the 100 mA load-current rating with **2 mA LED current** and recommends at least **3 mA** LED drive above 60 °C. The LED drop is 0.9–1.5 V at 5 mA; choose the resistor for the actual logic-voltage range and check its worst-case current.

```text
Control output ── resistor ── pin 1 A
Control return ────────────── pin 2 K
Load supply ── pin 4 OUTA  CPC1017N  pin 3 OUTB ── load ── return
```

> [!WARNING]
> The 16 Ω maximum on-resistance can produce a substantial voltage drop and heat at 100 mA. At that current, the worst-case drop is 1.6 V and dissipation is 0.16 W; verify both against the load and temperature limits. The device does not provide a mechanical air gap or replace protective disconnection.

## Source

- [Littelfuse CPC1017N datasheet](https://www.littelfuse.com/assetdocs/littelfuse-integrated-circuits-cpc1017n-datasheet?assetguid=b4f177f1-629f-4104-97a5-8b8d709e83de)
