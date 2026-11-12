## Overview

The **TMC2209-LA** is a two-phase stepper driver IC with STEP/DIR control, StealthChop2 quiet operation, SpreadCycle, StallGuard4 load detection, CoolStep current control, and optional single-wire UART configuration. It accepts **4.75–28 V** at the motor supply and a separate **3.3 V or 5 V** digital I/O supply. The datasheet rates coil current up to **2 A RMS (2.8 A peak)**; achievable continuous current depends on layout and cooling. This page describes the **bare QFN-28 IC**, viewed from above.

## QFN-28 pinout

```text
               28 VS  27 BRB  26 OB1  25 NC  24 OA1  23 BRA  22 VS
             ┌─────────────────────────────────────────────────────┐
     OB2   1 │                                                     │ 21  OA2
     ENN   2 │                                                     │ 20  STDBY
     GND   3 │                                                     │ 19  DIR
     CPO   4 │                    TMC2209                          │ 18  GND
     CPI   5 │                                                     │ 17  VREF
     VCP   6 │                                                     │ 16  STEP
  SPREAD   7 │                                                     │ 15  VCC_IO
             └─────────────────────────────────────────────────────┘
   8 5VOUT  9 MS1_AD0  10 MS2_AD1  11 DIAG  12 INDEX  13 CLK  14 PDN_UART
                    Exposed underside pad = GND
```

| Pin group | Purpose |
|---|---|
| `VS` 22, 28 | Motor supply; bypass close to the exposed ground pad |
| `OB1` 26 / `OB2` 1 | Motor coil B outputs |
| `OA1` 24 / `OA2` 21 | Motor coil A outputs |
| `BRA` 23 / `BRB` 27 | Current-sense returns; ground them only when internal sensing is configured |
| `VCC_IO` 15 | Digital I/O supply |
| `ENN` 2 | Active-low output enable; high leaves motor outputs floating |
| `STEP` 16 / `DIR` 19 | Step and direction control |
| `PDN_UART` 14 | Standstill current control or single-wire UART data |
| `MS1_AD0` 9 / `MS2_AD1` 10 | Standalone microstep setting or two-bit UART address |
| `SPREAD` 7 | Low selects StealthChop2; high selects SpreadCycle |
| `DIAG` 11 / `INDEX` 12 | Driver-error or stall indication, and index-pulse output |
| `STDBY` 20 | High disables the internal regulator for low-power standby |
| `CLK` 13 | Optional external clock; tie to ground for the internal clock |
| `VREF` 17 | Analog current reference; use depends on the sense mode |
| `5VOUT` 8 | Internal 5 V regulator output; bypass with 2.2–4.7 µF |
| `CPO` 4 / `CPI` 5 / `VCP` 6 | Charge-pump capacitor connections |
| `GND` 3, 18 and exposed pad | Ground and thermal return |
| `NC` 25 | Unused lead; may connect to ground for routing |

## Standalone settings and UART

The MS pins have internal pull-downs. With standalone pin configuration selected, the datasheet gives these settings:

| MS2_AD1 | MS1_AD0 | Step size |
|---|---|---|
| Low | Low | 1/8 |
| Low | High | 1/32 |
| High | Low | 1/64 |
| High | High | 1/16 |

The same pins select one of four UART slave addresses when using the single-wire `PDN_UART` interface. UART configuration can set the microstep resolution and tune current, chopper behavior, and StallGuard4. MicroPlyer interpolation smooths incoming steps to 1/256 microsteps. `DIAG` goes high on a configured stall indication **or** a driver error; a host must distinguish those conditions for sensorless homing.

## Power and layout

- Place a **22 nF, 50 V** capacitor between CPO and CPI and **100 nF** between VCP and VS. Bypass 5VOUT to ground with **2.2–4.7 µF** close to the IC.
- Bypass VS locally with ceramic and bulk capacitance. The standard application circuit recommends at least **100 µF** near the driver; motor deceleration can feed energy back to the supply.
- Connect the exposed pad to a ground plane with thermal vias. Place sense resistors and filter capacitors close to their pins.
- Choose the current setting, sensing mode, and thermal design for the motor and PCB. Internal MOSFET sensing needs its specified configuration before the outputs are enabled.

A SilentStepStick or other carrier has its own header wiring and current-setting circuit. Check that board's schematic for connector order, UART wiring, and current calibration. See the [TMC2209 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf) for limits, application circuits, and registers.
