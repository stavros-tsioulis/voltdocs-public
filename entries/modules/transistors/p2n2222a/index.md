## Overview

The **onsemi P2N2222A** is a plastic **TO-92** NPN transistor for signal amplification and low-side switching. This page follows the [onsemi P2N2222A datasheet](https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf). It is a separate entry from the metal-can 2N2222A because the packages have different lead orders and ratings.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Collector-emitter voltage, `VCEO` | 40 V | Absolute maximum rating |
| Continuous collector current, `IC` | 600 mA | Absolute maximum rating |
| Ambient power dissipation | 625 mW | `TA = 25 °C`; derate at higher ambient temperature |
| Collector-emitter saturation voltage | 0.3 V max | `IC = 150 mA`, `IB = 15 mA` |
| Package | TO-92 | Case 29, Style 17 |

## Terminals

With the **flat, marked face toward you and leads pointing down**, the onsemi TO-92 package is `C–B–E` from left to right:

```pinout
ic
```

| Lead | Name | Function |
|---:|---|---|
| 1 | `C` — collector | Load connection in the usual NPN low-side switch. |
| 2 | `B` — base | Current-controlled input; add a series base resistor. |
| 3 | `E` — emitter | Return path, normally ground for low-side switching. |

This assignment applies to **onsemi P2N2222A TO-92**. Other 2222-family parts can use another order; check the exact maker and package.

## Electrical characteristics

The 40 V and 600 mA figures are absolute limits. The datasheet specifies a maximum 0.3 V collector-emitter saturation drop at `IC = 150 mA`, `IB = 15 mA`. Estimate heating from `P ≈ VCE × IC`, then compare it with the ambient power rating after temperature derating.

## Usage

For a 100 mA inductive load, start with an approximate 10 mA base-drive target for saturated switching, then calculate the base resistor from the available drive voltage and the GPIO's current limit. A flyback diode belongs across the load with its cathode at the positive supply and anode at the collector. Confirm the actual circuit against the datasheet's operating conditions.

## Common mistakes

- **Copying the metal-can 2N2222A lead order.** The onsemi P2N2222A plastic package uses collector, base, emitter on leads 1, 2, 3.
- **Driving the base directly from a GPIO.** Use a resistor to limit base and GPIO current.
- **Using absolute ratings as a design point.** Check collector voltage, current, package dissipation, and ambient temperature together.

## Notes & further reading

[onsemi P2N2222A datasheet](https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf); [onsemi TO-18 2N2222A datasheet](https://www.onsemi.com/download/data-sheet/pdf/2n2222a-d.pdf).
