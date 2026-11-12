## Overview

The **DRV8302** is the hardware-configured companion to TI's DRV8301. It drives six **external N-channel MOSFET gates** for a three-phase motor bridge and includes two current-shunt amplifiers and a 1.5 A buck converter. Its gate-driver supply operates from **8–60 V**. The **1.7 A source / 2.3 A sink** ratings refer to peak gate-drive current, not motor current. This page describes the **DCA HTSSOP-56** package, including exposed ground PowerPAD pin 57.

## HTSSOP-56 connections

| Lead(s) | Signal(s) | Purpose |
|---|---|---|
| 1–4 | `RT_CLK`, `COMP`, `VSENSE`, `PWRGD` | Buck timing/clock, compensation, voltage feedback, power-good output |
| 5, 6 | `nOCTW`, `nFAULT` | Open-drain warning and fault outputs; use external pull-ups |
| 7 | `DTC` | Dead-time adjustment resistor |
| 8–11 | `M_PWM`, `M_OC`, `GAIN`, `OC_ADJ` | Hardware PWM mode, overcurrent mode, amplifier gain, and trip threshold |
| 12 | `DC_CAL` | Shunt-amplifier offset calibration input |
| 13–15 | `GVDD`, `CP1`, `CP2` | Gate-drive regulator bypass and charge-pump capacitor |
| 16 | `EN_GATE` | Gate-driver and current-amplifier enable |
| 17–22 | `INH_A`, `INL_A`, `INH_B`, `INL_B`, `INH_C`, `INL_C` | Three high/low PWM input pairs |
| 23, 27, 28 | `DVDD`, `AVDD`, `AGND` | Internal regulator bypass outputs and analog ground |
| 24–26 | `REF`, `SO1`, `SO2` | Shunt-amplifier reference and outputs |
| 29 | `PVDD1` | Gate-driver and analog supply |
| 30–33 | `SP2`, `SN2`, `SP1`, `SN1` | Differential current-shunt inputs |
| 34–38 | `SL_C`, `GL_C`, `SH_C`, `GH_C`, `BST_C` | Phase-C source sense, gate drives, and bootstrap |
| 39–43 | `SL_B`, `GL_B`, `SH_B`, `GH_B`, `BST_B` | Phase-B equivalents |
| 44–48 | `SL_A`, `GL_A`, `SH_A`, `GH_A`, `BST_A` | Phase-A equivalents |
| 49 | `BIAS` | Bias resistor or capacitor to ground per TI |
| 50, 51 / 52 / 53, 54 | `PH` / `BST_BK` / `PVDD2` | Buck switch node, bootstrap, and buck supply |
| 55, 56 | `EN_BUCK`, `SS_TR` | Buck enable and soft-start/tracking input |
| Exposed 57 | `GND` | Electrical and thermal ground pad |

## Hardware setup

Drive `M_PWM` low for **six independent PWM inputs**. Drive it high for **three PWM inputs at `INH_A/B/C`**, with complementary low-side signals generated inside the IC. `M_OC` low selects cycle-by-cycle limiting; high shuts down the affected channel on overcurrent. `GAIN` low selects **10 V/V**, high selects **40 V/V** for the current-shunt amplifiers. Set `OC_ADJ` with a voltage divider to choose the overcurrent trip point. These pins need defined levels; use the voltage thresholds in the datasheet.

`PVDD1` powers the gate driver and analog section, while `PVDD2` powers the buck converter. Bypass both and provide the external buck inductor, bootstrap, feedback, and compensation parts. `DVDD`, `AVDD`, and `GVDD` are internal regulator outputs requiring local capacitors; they are not general external supplies. Route the shunt inputs close to their resistors, use pull-ups for the open-drain status pins, and solder PowerPAD 57 to ground copper with thermal vias.

See the [TI DRV8302 datasheet](https://www.ti.com/lit/ds/symlink/drv8302.pdf) for switching truth tables, power sequencing, and component values.
