## Overview

The **RP2350** family provides two selectable CPU architectures: dual Arm Cortex-M33 cores or dual Hazard3 RISC-V cores. It has 520 KB on-chip SRAM, three PIO blocks with 12 state machines total, USB 1.1 host/device hardware, and an external QSPI flash interface. RP2354 variants include on-package flash. This entry's pinout is for the **60-pin QFN RP2350A/RP2354A**. The 80-pin B variants expose additional GPIO and ADC inputs with different lead numbering.

## Quick reference

| Parameter | RP2350A / RP2354A |
|---|---|
| Maximum CPU clock | 150 MHz |
| SRAM | 520 KB |
| User GPIO | 30 (GPIO0–GPIO29) |
| External ADC inputs | Four (GPIO26–GPIO29) |
| PIO | Three blocks, four state machines each |
| Package | QFN-60, 7 × 7 mm, with exposed ground pad |
| Program storage | External QSPI flash on RP2350A; RP2354A includes 2 MB flash |

## Pin groups

| Leads | Function | Connection guidance |
|---|---|---|
| 1, 11, 20, 30, 38, 45 | IOVDD | I/O supply pins; connect and decouple each according to the reference design. |
| 6, 23, 39 | DVDD | Core-domain supply connections; follow the regulator and decoupling circuit in the datasheet. |
| 44 | ADC_AVDD | Analog supply for the ADC; filter and decouple for low noise. |
| 21, 22 | XIN, XOUT | External crystal or clock source connection. |
| 24, 25, 26 | SWCLK, SWDIO, RUN | Debug clock/data and active-low run/reset. Keep accessible during bring-up. |
| 40–43 | GPIO26–GPIO29 | GPIO or ADC0–ADC3 inputs. |
| 46–50 | VREG_AVDD, VREG_PGND, VREG_LX, VREG_VIN, VREG_FB | Internal regulator supply, ground, switch, input, and feedback circuit. Copy the recommended regulator layout. |
| 51–53 | USB_DM, USB_DP, USB_OTP_VDD | USB data pair and USB/OTP supply. Follow the USB power and routing guidance. |
| 54–60 | QSPI_IOVDD and QSPI signals | External flash supply and serial flash interface. |
| Exposed pad | GND | Connect to the ground plane as specified for the package. |

## Design notes

- A Raspberry Pi Pico 2 includes a regulator, flash, USB connector, and 40-pin board header. Its header numbers are not the RP2350 package lead numbers.
- RP2350B/RP2354B use a QFN-80 package and expose GPIO30–GPIO47 and four more external ADC inputs; use their own package pinout.
- Route the switch-mode regulator and flash signals using the Raspberry Pi reference circuit and layout guidance. Stable boot depends on the flash interface and its supply.
- Check the silicon revision and the current datasheet errata when selecting pull resistors or input circuitry.
