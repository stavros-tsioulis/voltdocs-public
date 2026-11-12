## Overview

The **DRV8301** is a Texas Instruments three-phase gate driver for six **external N-channel MOSFETs**. It integrates two differential current-shunt amplifiers, a 1.5 A buck converter, charge-pump/bootstrap circuits, and SPI configuration and fault reporting. The gate-driver supply operates over **6–60 V**; the 1.7 A source and 2.3 A sink figures describe **peak gate-drive current**, not motor phase current. The pinout below is the **DCA HTSSOP-56** package with exposed PowerPAD pin 57.

## HTSSOP-56 connections

| Lead(s) | Signal(s) | Purpose |
|---|---|---|
| 1–4 | `RT_CLK`, `COMP`, `VSENSE`, `PWRGD` | Buck frequency/clock, compensation, voltage feedback, power-good output |
| 5, 6 | `nOCTW`, `nFAULT` | Open-drain warning and fault outputs; add pull-ups |
| 7 | `DTC` | Dead-time adjustment resistor |
| 8–11 | `nSCS`, `SDI`, `SDO`, `SCLK` | SPI chip select, data in/out, and clock |
| 12 | `DC_CAL` | Shunt-amplifier offset calibration input |
| 13–15 | `GVDD`, `CP1`, `CP2` | Gate-drive regulator bypass and charge-pump capacitor |
| 16 | `EN_GATE` | Gate-driver and current-amplifier enable |
| 17–22 | `INH_A`, `INL_A`, `INH_B`, `INL_B`, `INH_C`, `INL_C` | Three high/low PWM input pairs |
| 23, 27, 28 | `DVDD`, `AVDD`, `AGND` | Internal regulator bypass outputs and analog ground |
| 24–26 | `REF`, `SO1`, `SO2` | Current-amplifier bias reference and outputs |
| 29 | `PVDD1` | Gate-driver and analog supply |
| 30–33 | `SP2`, `SN2`, `SP1`, `SN1` | Differential shunt-amplifier inputs |
| 34–38 | `SL_C`, `GL_C`, `SH_C`, `GH_C`, `BST_C` | Phase-C low/high source sense, gate drives, and bootstrap |
| 39–43 | `SL_B`, `GL_B`, `SH_B`, `GH_B`, `BST_B` | Phase-B equivalents |
| 44–48 | `SL_A`, `GL_A`, `SH_A`, `GH_A`, `BST_A` | Phase-A equivalents |
| 49 | `VDD_SPI` | 3.3 V or 5 V SPI logic supply from the host |
| 50, 51 / 52 / 53, 54 | `PH` / `BST_BK` / `PVDD2` | Buck switch node, bootstrap, and separate buck supply |
| 55, 56 | `EN_BUCK`, `SS_TR` | Buck enable and soft-start/tracking input |
| Exposed 57 | `GND` | Electrical and thermal ground pad |

## Connection notes

Supply and bypass `PVDD1` for the gate driver and `PVDD2` for the buck converter. The two supplies are separate pins; follow TI's voltage and sequencing guidance for the application. `DVDD`, `AVDD`, and `GVDD` are internal regulator outputs that require their specified capacitors; TI does not rate DVDD or AVDD as external load supplies. Give the SPI interface its own `VDD_SPI` logic supply matching the MCU.

Use `EN_GATE` for the motor gate driver and `EN_BUCK` for the buck converter. The buck requires its external inductor, bootstrap capacitor, compensation, and feedback network. Route `SP1/SN1` and `SP2/SN2` to the shunt resistors with short, quiet traces. `nFAULT`, `nOCTW`, and `PWRGD` are open-drain outputs requiring pull-ups. Solder PowerPAD 57 to the ground plane and add thermal vias.

See the [TI DRV8301 datasheet](https://www.ti.com/lit/ds/symlink/drv8301.pdf) for the application circuit, SPI registers, power-up sequence, and layout requirements.
