## Overview

The **TMC2130-LA** is a two-phase bipolar stepper driver with STEP/DIR control and an SPI configuration interface. StealthChop supports quiet movement, SpreadCycle handles dynamic current control, and StallGuard2 measures motor load for applications such as sensorless homing. CoolStep can reduce current according to load. The **bare QFN-36 IC** accepts **4.75–46 V** at its motor supply and **3.3 V or 5 V** digital I/O. Trinamic lists **1.2 A RMS** as the QFN continuous-current figure, with **2.5 A short-time peak**; actual temperature depends on the PCB and cooling.

## QFN-36 connections

The following lead numbers are for TMC2130-LA, not a SilentStepStick carrier. The TQFP-48 version has different numbers.

| Leads | Signals | Use |
|---|---|---|
| 1 | `CLK` | Optional external clock; tie to ground for internal clock |
| 2–5 | `CSN_CFG3`, `SCK_CFG2`, `SDI_CFG1`, `SDO_CFG0` | SPI chip select, clock, data in/out, or standalone configuration inputs |
| 6, 7 | `STEP`, `DIR` | Motion pulse and direction |
| 8 | `VCC_IO` | 3.3 V or 5 V digital I/O supply |
| 9 | `DNC` | Do not connect |
| 10 | `SPI_MODE` | High selects SPI; low selects standalone configuration; internal pull-up |
| 11 | `NC` | Unused lead; connect to ground per datasheet |
| 12, 35 | `GNDP` | Power ground |
| 13, 15 | `OB1`, `OB2` | Motor coil B outputs |
| 14 | `BRB` | Coil-B current-sense resistor return |
| 16, 31 | `VS` | Motor supply; bypass locally |
| 17–19 | `DCO`, `DCEN_CFG4`, `DCIN_CFG5` | DcStep status and control, or standalone configuration |
| 20, 21 | `DIAG0`, `DIAG1` | Configurable diagnostic outputs |
| 22 | `DRV_ENN_CFG6` | Active-low power-stage enable; high floats motor outputs |
| 23 | `AIN_IREF` | Analog current reference or internal-sense reference |
| 24 | `GNDA` | Analog ground |
| 25, 26 | `5VOUT`, `VCC` | Internal regulator output and 5 V logic/charge-pump supply |
| 27–29 | `CPO`, `CPI`, `VCP` | Charge-pump capacitor connections |
| 30 | `VSA` | Analog supply for internal 5 V regulator, normally tied to VS |
| 32, 34 | `OA2`, `OA1` | Motor coil A outputs |
| 33 | `BRA` | Coil-A current-sense resistor return |
| 36 | `TST_MODE` | Test mode input; tie to ground |
| Exposed pad | `GNDD` | Digital ground and thermal connection |

## Configuration and layout

With `SPI_MODE` high, use `CSN`, `SCK`, `SDI`, and `SDO` for SPI transactions while `STEP` and `DIR` control movement. Pull `SPI_MODE` low for standalone operation with the CFG functions instead. The SPI registers set current scale, microstep resolution, chopper behavior, and diagnostic routing. `DIAG0` and `DIAG1` are configurable; do not assume a fixed stall polarity without setting and reading the relevant registers. StallGuard2 behavior depends on motor speed and must be tuned in the actual mechanism.

Place the sense resistors and supply capacitors close to their leads. The standard application circuit uses a **22 nF** capacitor between CPO and CPI, **100 nF** from VCP to VS, and at least **100 µF** near the motor supply. Bypass 5VOUT and VCC as shown in the datasheet. Connect GNDP, GNDA, and the exposed GNDD pad to a low-impedance ground plane; thermal vias under the pad help remove heat.

SilentStepStick carrier boards add headers, capacitors, and current-sense parts whose wiring varies by manufacturer. Check the carrier schematic before assigning its header pins or current calibration. See the [TMC2130 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2130_datasheet_rev1.15.pdf) for the application circuit, SPI registers, and electrical limits.
