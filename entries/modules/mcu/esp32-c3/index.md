## Overview

The **ESP32-C3** is a single-core, 160 MHz RISC-V microcontroller with 2.4 GHz Wi-Fi, Bluetooth 5 LE, 400 KB SRAM, and USB Serial/JTAG. This entry describes the **32-lead QFN chip** with exposed ground pad, viewed from above. It does not use a development board's header numbering. The bare ESP32-C3 needs external SPI flash; some related chip variants integrate flash inside the package.

## QFN-32 lead map

| Leads | Signals | Use |
|---|---|---|
| 1 | `LNA_IN` | 2.4 GHz RF path to the antenna network |
| 2, 3 | `VDD3P3` | Main 3.3 V supply |
| 4, 5 | `XTAL_32K_P / GPIO0`, `XTAL_32K_N / GPIO1` | Optional 32 kHz crystal, GPIO, or ADC1 channels 0–1 |
| 6, 8 | `GPIO2`, `GPIO3` | GPIO and ADC1 channels 2–3; GPIO2 is a strapping pin |
| 7 | `CHIP_EN` | Chip enable/reset input |
| 9, 10, 12, 13 | `MTMS / GPIO4`, `MTDI / GPIO5`, `MTCK / GPIO6`, `MTDO / GPIO7` | JTAG or GPIO |
| 11 | `VDD3P3_RTC` | RTC supply domain |
| 14–16 | `GPIO8`, `GPIO9`, `GPIO10` | GPIO; GPIO8 and GPIO9 have boot-strapping roles |
| 17 | `VDD3P3_CPU` | CPU supply domain |
| 18 | `VDD_SPI / GPIO11` | Flash supply or configured GPIO function |
| 19–24 | `SPIHD / GPIO12`, `SPIWP / GPIO13`, `SPICS0 / GPIO14`, `SPICLK / GPIO15`, `SPID / GPIO16`, `SPIQ / GPIO17` | SPI0/1 flash interface on the bare chip |
| 25, 26 | `GPIO18 / USB_D-`, `GPIO19 / USB_D+` | GPIO or USB Serial/JTAG data pair |
| 27, 28 | `U0RXD / GPIO20`, `U0TXD / GPIO21` | UART0 receive/transmit or GPIO |
| 29, 30 | `XTAL_N`, `XTAL_P` | Main crystal oscillator connections |
| 31, 32 | `VDDA` | Analog supply |
| 33 | `GND` exposed pad | Ground and thermal pad beneath the package |

Lead numbers run counterclockwise around the package in Espressif's top-view drawing. The 16-GPIO FH4X and FH4AZ variants leave leads 19–24 unbonded; check the exact orderable part before designing a PCB.

## Design notes

- Supply the required power domains within the datasheet's **3.0–3.6 V** operating range and decouple each domain close to its pins. GPIOs are 3.3 V domain signals, not 5 V inputs.
- The bare chip needs a suitable antenna matching path from `LNA_IN`, a main crystal, and a bootable flash connection. An ESP32-C3 module or board already includes some of these parts and exposes a different connector pinout.
- `GPIO2`, `GPIO8`, and `GPIO9` are strapping pins. Their levels around reset affect boot behavior; check attached circuits and the datasheet's strapping table.
- USB Serial/JTAG uses `GPIO18` and `GPIO19`; UART0 uses leads 27 and 28 by default. Pin multiplexing can assign many peripheral functions to GPIOs, subject to flash, USB, and boot restrictions.

See the [Espressif ESP32-C3 series datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf) for the package drawing, variant comparison, power scheme, and PCB recommendations.
