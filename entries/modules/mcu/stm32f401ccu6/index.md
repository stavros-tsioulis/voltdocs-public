## Overview

The **STM32F401CCU6** is an 84 MHz Cortex-M4 microcontroller with an FPU, 256 KB flash, 64 KB SRAM, USB OTG full-speed controller, and a 12-bit ADC. This entry documents the **UFQFPN48 IC**. Black Pill boards add their own power, clock, USB, LED, and header wiring.

## Quick reference

| Parameter | Value |
|---|---|
| Digital supply VDD | 1.7–3.6 V; check operating limits for the chosen clock and peripherals |
| Core clock | Up to 84 MHz |
| Memory | 256 KB flash; 64 KB SRAM |
| Package | 48-lead UFQFPN, 7 × 7 mm |
| GPIO | 36 package leads with GPIO capability, including oscillator pins |
| ADC | 12-bit; ten external ADC inputs are bonded out on this package |
| Debug | SWD on PA13 (lead 34) and PA14 (lead 37) |

## Important leads

| Leads | Signal | Use |
|---|---|---|
| 24, 36, 48; 23, 35, 47 | VDD; VSS | Connect every supply and ground lead; decouple near each supply pair. |
| 9, 8 | VDDA/VREF+; VSSA/VREF− | Analog supply and reference. Follow the datasheet supply filtering and decoupling guidance. |
| 1 | VBAT | Supply for the backup domain; tie to VDD when a separate backup supply is absent. |
| 22 | VCAP_1 | Internal regulator output; connect the specified 2.2 µF low-ESR capacitor to ground. Do not power external loads. |
| 7 | NRST | Active-low reset. |
| 44 | BOOT0 | Selects boot mode at reset. Set a defined level for normal application boot. |
| 5, 6 | PH0/OSC_IN, PH1/OSC_OUT | High-speed external clock or crystal connection when configured. |
| 3, 4 | PC14/OSC32_IN, PC15/OSC32_OUT | Optional low-speed external crystal. |
| 32, 33 | PA11, PA12 | USB FS D− and D+ alternate functions. |
| 34, 37 | PA13, PA14 | SWDIO and SWCLK. Keep accessible during bring-up. |

The pinout uses the manufacturer's **top-view package lead numbers**. Alternate functions and ADC channels must be checked for the exact lead in the ST datasheet before choosing a peripheral mapping.

## Design notes

- The UFQFPN48 package exposes fewer ADC inputs than larger STM32F401 packages. Count package leads when assigning sensors.
- Some GPIO pins tolerate higher input voltages only in specified modes. Check the pin type and injection-current limits before connecting 5 V logic.
- USB operation needs the correct clock configuration and board-level USB power and protection circuit.
- A Black Pill's PC13 LED and power header are board features. Their wiring is not inherent to the bare STM32F401CCU6.
