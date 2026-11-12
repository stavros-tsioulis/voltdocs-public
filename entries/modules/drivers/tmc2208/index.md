## Overview

The **TMC2208** is an Analog Devices/Trinamic two-phase stepper driver with integrated H-bridges, StealthChop2 quiet current control, SpreadCycle, STEP/DIR control, and optional single-wire UART configuration. It operates from a **4.75–36 V motor supply** and a separate **3.3 V or 5 V digital I/O supply**. The IC supports up to **2 A peak coil current** with suitable thermal design; the usable continuous current depends on the board and cooling. The pinout here is the **bare TMC2208-LA QFN-28**, viewed from above.

## QFN-28 pinout

```text
               28 VS  27 BRB  26 OB1  25 NC  24 OA1  23 BRA  22 VS
             ┌─────────────────────────────────────────────────────┐
     OB2   1 │                                                     │ 21  OA2
     ENN   2 │                                                     │ 20  NC
     GND   3 │                                                     │ 19  DIR
     CPO   4 │                    TMC2208                          │ 18  GND
     CPI   5 │                                                     │ 17  VREF
     VCP   6 │                                                     │ 16  STEP
      NC   7 │                                                     │ 15  VCC_IO
             └─────────────────────────────────────────────────────┘
       8 5VOUT   9 MS1   10 MS2   11 DIAG   12 INDEX   13 CLK   14 PDN_UART
                    Exposed underside pad = GND
```

| Pin group | Purpose |
|---|---|
| `VS` 22, 28 | Motor power; bypass locally to the exposed ground pad |
| `OB1` 26 / `OB2` 1 | Motor coil B outputs |
| `OA1` 24 / `OA2` 21 | Motor coil A outputs |
| `BRA` 23 / `BRB` 27 | Current-sense resistor returns for coils A/B; ground them in internal-sense mode |
| `VCC_IO` 15 | Digital I/O supply for the host logic level |
| `ENN` 2 | Active-low output enable; high leaves the outputs floating |
| `STEP` 16 / `DIR` 19 | Step and direction control |
| `PDN_UART` 14 | Standstill current control or optional single-wire UART |
| `MS1` 9 / `MS2` 10 | Standalone microstep setting inputs |
| `DIAG` 11 / `INDEX` 12 | Diagnostic and index-pulse outputs |
| `CLK` 13 | Optional external clock; tie to ground for the internal clock |
| `VREF` 17 | Analog current reference; function depends on sense mode |
| `5VOUT` 8 | Internal 5 V regulator output, bypassed with 2.2–4.7 µF |
| `CPO` 4 / `CPI` 5 / `VCP` 6 | Charge-pump capacitor connections |
| `GND` 3, 18 and exposed pad | Ground and thermal return |
| `NC` 7, 20, 25 | Unused pins; leave open or ground as specified by Trinamic |

## Standalone microstep settings

With register overrides disabled, the internal pull-downs on MS1 and MS2 select:

| MS2 | MS1 | Step size |
|---|---|---|
| Low | Low | 1/8 |
| Low | High | 1/2 |
| High | Low | 1/4 |
| High | High | 1/16 |

The driver can interpolate incoming steps to 1/256 microsteps through MicroPlyer. Additional current and step settings are available through UART. The `PDN_UART` pin combines standstill current reduction and UART data; configure the selected mode before wiring it to a host.

## Layout and power notes

- Bypass both VS motor-supply pins with nearby ceramic and bulk capacitors; Trinamic recommends at least 47 µF of bulk capacitance for the motor supply.
- Connect the underside pad to the ground plane with thermal vias. It provides the power-driver and analog ground return as well as heat transfer.
- Place the 22 nF capacitor directly between CPO and CPI, the 100 nF capacitor between VCP and VS, and the 2.2–4.7 µF capacitor from 5VOUT to ground.
- Use a current setting and sense-resistor arrangement appropriate to the motor and PCB. External sense resistors give more precise regulation; internal MOSFET sensing requires BRA and BRB tied to ground.

A SilentStepStick or other carrier adds its own connector, capacitors, and current-setting circuit. Check that board's schematic for header pin order and VREF calibration. See the [TMC2208 family datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2202_TMC2208_TMC2224_datasheet_rev1.14.pdf) for electrical limits, application circuits, and UART settings.
