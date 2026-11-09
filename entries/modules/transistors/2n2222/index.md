## Overview

The **onsemi 2N2222A** is an NPN switching transistor in a **TO-18 metal can**. It can amplify a small base current or switch a load connected to its collector. This page uses the ratings and lead numbering from [onsemi's TO-18 2N2222A datasheet](https://www.onsemi.com/download/data-sheet/pdf/2n2222a-d.pdf). Plastic P2N2222A parts are documented separately because their pin order and limits differ.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Collector-emitter voltage, `VCEO` | 50 V | Absolute maximum rating |
| Continuous collector current, `IC` | 800 mA | Absolute maximum rating |
| Ambient power dissipation | 500 mW | `TA = 25 °C`; derate at higher ambient temperature |
| Collector-emitter saturation voltage | 0.3 V max | `IC = 150 mA`, `IB = 15 mA` |
| Package | TO-18 | Metal can, Case 206AA, Style 1 |

## Terminals

| Datasheet lead number | Terminal | Function |
|---:|---|---|
| 1 | `E` — emitter | Return path for emitter current in the usual NPN low-side switch. |
| 2 | `B` — base | Current-controlled input; drive through a resistor. |
| 3 | `C` — collector | Connects to the load in the usual low-side switch. |

**Use the TO-18 package drawing in the datasheet to orient the numbered leads.** The metal can is not interchangeable with a flat-faced TO-92 drawing. The onsemi **P2N2222A TO-92** part uses `C–B–E` for leads 1–3 and has different ratings.

## Electrical characteristics

The 50 V and 800 mA figures are absolute limits, not simultaneous operating targets. At `IC = 150 mA` and `IB = 15 mA`, onsemi specifies up to 0.3 V collector-emitter saturation voltage. Estimate transistor heating as `P ≈ VCE × IC` and check the 500 mW ambient rating and its temperature derating. Current gain varies with current and temperature; do not rely on a single typical gain for a saturated switch.

## Usage

For a 100 mA relay coil switched from a 5 V GPIO, a forced gain of 10 calls for roughly 10 mA of base current. With an assumed 0.8 V base-emitter drop, `RB ≈ (5 V − 0.8 V) / 10 mA = 420 Ω`; a nearby standard value is 430 Ω. Verify that the GPIO can safely source the required current. Put a flyback diode across an inductive coil with its cathode at the positive supply and its anode at the transistor collector.

## Common mistakes

- **Using a TO-92 lead diagram for a TO-18 can.** Check the package and manufacturer part number before wiring; lead numbering differs among 2222-family parts.
- **Omitting the base resistor.** A GPIO connected directly to the base can exceed its output-current limit.
- **Treating 800 mA as a usable current at any temperature.** Check power dissipation and thermal derating at the actual collector current and voltage.

## Notes & further reading

The [onsemi 2N2222A datasheet](https://www.onsemi.com/download/data-sheet/pdf/2n2222a-d.pdf) is the source for this package and these limits. The [onsemi P2N2222A datasheet](https://www.onsemi.com/pdf/datasheet/p2n2222a-d.pdf) describes the separate plastic version.
