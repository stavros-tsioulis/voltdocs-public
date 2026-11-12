## Overview

The **PY32F002A** is a Puya Cortex-M0+ microcontroller family rated for a 1.7–5.5 V external supply and a maximum 24 MHz CPU clock. Family members provide up to 20 KB Flash and 3 KB SRAM, a 12-bit ADC, two comparators, USART, SPI, I2C, and Serial Wire Debug. Pin assignments vary substantially by package. The interactive pinout and connections below are specifically for **PY32F002AF15P in TSSOP-20**; use the Puya datasheet for SOP-8, SOP-16, QFN-16, and QFN-20 parts.

## Quick reference

| Property | Value |
|---|---|
| Core | ARM Cortex-M0+ |
| Maximum system clock | 24 MHz |
| External supply | 1.7–5.5 V, applied to VCC |
| Flash / SRAM | Up to 20 KB / 3 KB, depending on order code |
| ADC | 12-bit; nine external channels on the TSSOP-20 pinout |
| Interfaces | USART1, SPI1, I2C, SWD |
| Operating temperature | −40 to +85 °C |

## TSSOP-20 pinout

```text
              ┌──────────────────────────┐
      VSS   1  │                          │ 20  VCC
PA13/SWDIO  2  │                          │ 19  PB1
PA14/SWCLK  3  │                          │ 18  PB2
      PB3   4  │                          │ 17  PB0
PB6/BOOT0   5  │  PY32F002AF15P          │ 16  PA7
      PA6   6  │                          │ 15  PA4
      PA5   7  │                          │ 14  PA3
PF0/OSC_IN  8  │                          │ 13  PA2
PF1/OSC_OUT 9  │                          │ 12  PA1
 PF2/NRST  10  │                          │ 11  PA0
              └──────────────────────────┘
```

Pin 5 is a shared **PB6 / PF4-BOOT0** lead. Pin 10 can be configured as **PF2 GPIO or NRST** through option bytes. After reset, pins 2 and 3 provide SWDIO and SWCLK respectively; leave them available for programming and debugging until firmware and option-byte behavior is established.

## Basic power and debug connections

- Connect **pin 20 VCC** to a supply within 1.7–5.5 V and **pin 1 VSS** to ground. Place a 100 nF ceramic bypass capacitor close to these leads.
- Connect a compatible SWD probe's **SWDIO to pin 2**, **SWCLK to pin 3**, and ground to pin 1. If using the reset line, connect the probe's reset signal to **pin 10** while that lead is configured as NRST.
- The BOOT0 function on pin 5 has an internal pull-down according to Puya's pin table. Check boot-mode settings before adding external strapping or reusing the lead as PB6.
- GPIO and peripheral functions are multiplexed. Confirm the alternate-function mapping and pin electrical limits in the datasheet before assigning a signal.

## Source

- [Puya PY32F002A datasheet, pin configuration and pin definition table](https://download.py32.org/Datasheet/en/PY32F002A_Datasheet_V0.2.pdf)
