## Overview

The **ATmega2560** is an 8-bit AVR microcontroller with 256 KB flash, 8 KB SRAM, 4 KB EEPROM, four USARTs, and a 16-channel 10-bit ADC. This entry's pinout is for the **100-lead TQFP IC**. The 100-ball CBGA uses ball coordinates, and the Arduino Mega 2560 has a separate board-header map.

## Quick reference

| Parameter | Value |
|---|---|
| Core clock | Up to 16 MHz for the ATmega2560 speed grade |
| Supply | 4.5–5.5 V for ATmega2560 at 16 MHz |
| Memory | 256 KB flash, 8 KB SRAM, 4 KB EEPROM |
| Digital I/O | Up to 86 lines |
| Analog inputs | 16 channels, 10-bit ADC (PF0–PF7 and PK0–PK7) |
| Serial interfaces | Four USARTs, SPI, TWI (I²C) |
| Package shown | 100-lead TQFP |

Application flash available after installing a bootloader depends on its size and the boot-section fuse settings; there is no fixed 8 KB reservation in the bare IC.

## Pin groups

| TQFP leads | Function | Design guidance |
|---|---|---|
| 10, 31, 61, 80; 11, 32, 62, 81 | VCC; GND | Connect every digital supply and ground lead and place local decoupling capacitors. |
| 100, 99, 98 | AVCC, GND, AREF | Supply AVCC even when the ADC is unused. Filter the analog rail and decouple AREF according to the selected reference. |
| 30, 33, 34 | RESET, XTAL2, XTAL1 | Active-low reset and external clock/crystal connections. Select the clock source with the fuses. |
| 19–22 | PB0–PB3 | SPI SS, SCK, MOSI, MISO alternate functions. |
| 43–46 | PD0–PD3 | TWI SCL/SDA and USART1 RX/TX alternate functions. |
| 2–3; 12–13; 63–64 | PE0–PE1; PH0–PH1; PJ0–PJ1 | USART0, USART2, and USART3 receive/transmit pins. |
| 90–97; 82–89 | PF0–PF7; PK0–PK7 | ADC0–ADC7 and ADC8–ADC15. |
| 51–60, 70–78 | External memory signals | Port C and Port A provide address and multiplexed address/data signals when the external memory interface is enabled. |

## Design notes

- Compare the TQFP lead number with the pinout JSON before wiring a peripheral. Arduino digital pin numbers are board mappings and do not equal IC lead numbers.
- Keep the SPI programming pins and RESET accessible if in-system programming is required.
- The datasheet's 40 mA GPIO value is an absolute maximum. Size loads against the recommended output-current and aggregate supply limits.
- The lower-voltage ATmega2560V speed grade has its own frequency-versus-voltage limits; do not apply the 16 MHz ATmega2560 rating to a lower-voltage design.
