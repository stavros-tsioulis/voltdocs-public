## Overview

**2205 2300 KV** describes a brushless outrunner with an approximately 22 mm diameter × 5 mm tall stator and a speed constant near 2300 rpm/V. These numbers do not identify one manufacturer's current, thrust, mounting, or propeller ratings. The **EMAX RS2205 2300 KV** is a documented example: EMAX specifies a 3S–4S lithium-polymer input class, 12N14P configuration, and approximately 30 g motor weight with wires.

## Quick reference

| Property | Value | Scope |
|---|---:|---|
| Motor type | Three-phase brushless outrunner | Requires an electronic speed controller (ESC) |
| Stator | 22 mm diameter × 5 mm height | EMAX RS2205 example |
| Speed constant | 2300 rpm/V | Approximate unloaded motor constant |
| Battery class | 3S–4S | EMAX RS2205 example; ESC must also match |
| Motor body | 27.9 mm diameter × 31.7 mm height | EMAX RS2205 example |
| Motor mass | Approximately 30 g with wires | EMAX RS2205 example |

## Connections and selection

Connect the three motor phase wires to the three motor outputs of a brushless ESC. The wires have no permanent positive or negative supply role. Swapping any two phases reverses rotation if the ESC configuration does not do so. Connect the battery and control signal to the ESC according to its own documentation; never apply a battery directly to a stationary phase pair as a normal drive method.

The 2300 KV figure is an approximate unloaded speed constant, not a maximum safe speed or power rating. Propeller load, battery voltage, cooling, and ESC settings determine current and temperature. EMAX quotes maximum thrust for a particular 4S and propeller combination; do not carry that number over to a different propeller or a generic 2205 motor. Verify motor mounting, propeller retention, and the selected model's test data.

## Sources

- [EMAX RS2205 RaceSpec 2300 KV product data](https://shop.emaxmodel.com/products/emax-rs2205-racespec-motor-cooling-series), stator, input class, dimensions, configuration, and propeller-specific test.
