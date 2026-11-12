## Overview

The **ATmega32U4** is an 8-bit AVR microcontroller with a full-speed USB device controller, 32 KB of flash, 2.5 KB of SRAM, 1 KB of EEPROM, and a 10-bit ADC. It can implement USB devices such as keyboards or serial adapters in firmware without a separate USB bridge. This entry describes the **44-lead IC**; development boards such as the Arduino Leonardo and Pro Micro have different header labels and power circuits.

## Quick reference

| Parameter | Value |
|---|---|
| Supply voltage | 2.7–5.5 V |
| Maximum CPU clock | 8 MHz at 2.7 V; 16 MHz at 4.5–5.5 V |
| Memory | 32 KB flash, 2.5 KB SRAM, 1 KB EEPROM |
| USB | Full-speed USB 2.0 device, 12 Mb/s |
| Analog inputs | Up to 12 channels, 10-bit ADC |
| Interfaces | USART, SPI, TWI (I²C), JTAG |
| Packages | 44-lead TQFP and QFN |

Usable application flash depends on the bootloader size and boot-section fuse settings; **4 KB is not reserved by the IC itself**.

## Pin groups

The accompanying pinout uses the manufacturer's top-view package numbering. TQFP and QFN leads share this numbering; confirm the orientation mark before routing a PCB.

| Leads | Function | Connection guidance |
|---|---|---|
| 3, 4 | USB D−, D+ | Connect to the USB connector through the series resistors specified in the datasheet (22 Ω typical). Route as a differential pair. |
| 2, 5, 6, 7 | UVCC, UGND, UCAP, VBUS | Supply and ground the USB pad, decouple UCAP with 1 µF, and use VBUS for bus-voltage sensing. Follow the datasheet's bus-powered or self-powered circuit. |
| 14, 34; 15, 23, 35, 43 | VCC; GND | Connect all supply and ground leads and place local decoupling capacitors close to the package. |
| 24, 44; 42 | AVCC; AREF | Connect both AVCC leads to the supply, even if the ADC is unused. Decouple AREF according to the chosen reference. |
| 16, 17 | XTAL2, XTAL1 | Connect the oscillator or clock source required by the clock fuses and USB configuration. |
| 13; 33 | RESET; PE2/HWB | RESET is active low. HWB participates in hardware boot entry when enabled by fuses. |
| 8–12, 28–30 | Port B | GPIO with alternate SPI, timer, and analog functions; see individual lead descriptions. |
| 18–22, 25–27 | Port D | GPIO with USART, TWI, timer, and other alternate functions. |
| 36–41 | Port F | Analog-capable GPIO. |

## Design notes

- Choose the clock source and fuses together. USB operation needs a clock configuration that supplies the USB engine correctly; a 16 MHz part also needs at least 4.5 V according to the speed grade.
- Check the USB power arrangement before tying VBUS to the application supply. Bus-powered and self-powered designs have different requirements.
- Treat the GPIO current limits in the datasheet as absolute limits, not normal operating targets. Check port and package current limits when driving multiple loads.
- Arduino pin numbers and Pro Micro header positions are board-specific mappings; use the IC lead numbers in this pinout for a custom PCB.
