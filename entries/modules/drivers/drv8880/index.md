## Overview

The **DRV8880** is a Texas Instruments bipolar stepper motor driver with two integrated H-bridges, a STEP/DIR microstepping indexer, and **Smart Tune** adaptive current decay. The recommended motor supply range is **6.5–45 V**. With suitable PCB thermal design, the part is rated for **2.0 A full-scale winding current** or **1.4 A RMS** at the conditions specified by TI. The pinout below is for the **PWP 28-pin HTSSOP**; the RHR WQFN has different lead numbers.

## Quick reference

| Property | Value |
|---|---|
| Motor supply | 6.5–45 V at both VM leads |
| Current ratings | 2.0 A full-scale, 1.4 A RMS; available current depends on thermal design |
| Microstepping | Full, 1/2, 1/4, 1/8, and 1/16 step via M0 and M1 |
| Current regulation | VREF, separate A/B sense resistors, TRQ0/TRQ1 scaling |
| Decay control | Smart Tune via ATE; DECAY0/DECAY1 when Smart Tune is disabled |
| Logic supply | Internal 3.3 V V3P3 regulator, up to 10 mA external load |
| Package | PWP HTSSOP-28 with exposed thermal pad |

## PWP HTSSOP-28 pinout

```text
               ┌──────────────────────────┐
       CPL   1  │                          │ 28  GND
       CPH   2  │                          │ 27  TRQ0
       VCP   3  │                          │ 26  TRQ1
        VM   4  │                          │ 25  M0
     AOUT1   5  │                          │ 24  M1
     AISEN   6  │                          │ 23  STEP
     AOUT2   7  │         DRV8880          │ 22  DIR
     BOUT2   8  │                          │ 21  ENABLE
     BISEN   9  │                          │ 20  DECAY0
     BOUT1  10  │                          │ 19  DECAY1
        VM  11  │                          │ 18  nFAULT
       GND  12  │                          │ 17  nSLEEP
       ATE  13  │                          │ 16  TOFF
      VREF  14  │                          │ 15  V3P3
               └──────────────────────────┘
           Exposed underside thermal pad = GND
```

The **ENABLE input is active high** on the bare IC. `nSLEEP` must also be high for operation. `STEP` advances the indexer on a rising edge, while `DIR` sets direction. `nFAULT` is open drain and requires a pull-up.

## Smart Tune and current setting

To use **Smart Tune**, pull **ATE pin 13 high before power-up or wake-up** and keep DECAY0 and DECAY1 low, as specified by TI. ATE can be tied to V3P3. With ATE low, DECAY0 and DECAY1 select the manual decay mode. `TOFF` is a separate three-level input for the chopper off-time.

The full-scale current is set by the VREF voltage and the external sense resistors from AISEN and BISEN to ground. The TRQ pins scale that setting:

| TRQ1 | TRQ0 | Current scale |
|---|---|---|
| Low | Low | 100% |
| Low | High | 75% |
| High | Low | 50% |
| High | High | 25% |

TI's design example uses **100 mΩ sense resistors** and **0.99 V VREF** for a **1.5 A full-scale** target at 100% torque scaling. Choose resistors and VREF from the [DRV8880 datasheet](https://www.ti.com/lit/ds/symlink/drv8880.pdf), accounting for current-limit accuracy, winding current, and thermal dissipation.

## Basic connections

- Connect both **VM pins 4 and 11** to the same 6.5–45 V motor supply and bypass each locally to ground, with appropriate bulk capacitance.
- Connect one motor winding between **AOUT1 pin 5** and **AOUT2 pin 7**, and the other between **BOUT1 pin 10** and **BOUT2 pin 8**.
- Connect **AISEN pin 6** and **BISEN pin 9** to separate current-sense resistors returned to ground.
- Fit the charge-pump capacitors to **CPL pin 1**, **CPH pin 2**, and **VCP pin 3** according to TI's reference circuit. Bypass **V3P3 pin 15** with a 0.47 µF ceramic capacitor.
- Connect **GND pins 12 and 28** and the underside thermal pad to ground copper for electrical and thermal performance.

A breakout carrier may expose a subset of these signals, rename its header pins, or invert enables through external circuitry. Use the carrier's own schematic for its connector wiring.
