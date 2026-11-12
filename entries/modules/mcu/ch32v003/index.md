## Overview

The **CH32V003** is a WCH 32-bit RISC-V microcontroller with 16 KB Flash, 2 KB SRAM, a 10-bit ADC, timers, USART, I²C, SPI, and single-wire `SWIO` programming/debug. It runs at up to 48 MHz from a 2.7–5.5 V supply. The number of accessible GPIO and peripheral signals depends on the package.

The pin tables below follow the [WCH-authored CH32V003 datasheet](https://www.makerwitawat.com/wp-content/uploads/2023/05/CH32V003DS0.pdf). The machine-readable `ic` pinout is for **CH32V003J4M6 SOP-8**; a separate `tssop20` pinout covers **CH32V003F4P6**.

## CH32V003J4M6 SOP-8 pinout

| Pin | Signal | Useful functions |
|---|---|---|
| 1 | `PD6 / PA1` | Shared package lead: PD6 can be USART RX or ADC6; PA1 can be ADC1 or oscillator input. Select the function through the device configuration. |
| 2 | `VSS` | Ground. |
| 3 | `PA2` | GPIO, ADC0, oscillator output, or timer output. |
| 4 | `VDD` | Positive supply. |
| 5 | `PC1` | GPIO, I²C SDA, or SPI NSS. |
| 6 | `PC2` | GPIO, I²C SCL, USART RTS, or timer break input. |
| 7 | `PC4` | GPIO, ADC2, timer output, or clock output. |
| 8 | `PD4 / PD5 / PD1` | Shared package lead with selectable functions including SPI clock, USART TX, ADC5/7, and `PD1/SWIO`. Keep it accessible for programming. |

SOP-8 has six external I/O leads, even though pins 1 and 8 expose multiple internal port functions. The aliases on a shared lead are **not independent physical pins**. Check the datasheet's alternate-function and remapping tables before assigning peripherals.

## CH32V003F4P6 TSSOP-20 pinout

| Pin | Signal | Main functions |
|---|---|---|
| 1 | `PD4` | GPIO, ADC7, USART clock, timer input. |
| 2 | `PD5` | GPIO, USART TX, ADC5. |
| 3 | `PD6` | GPIO, USART RX, ADC6. |
| 4 | `PD7` | GPIO or active-low reset. |
| 5 | `PA1` | GPIO, ADC1, oscillator input. |
| 6 | `PA2` | GPIO, ADC0, oscillator output. |
| 7 | `VSS` | Ground. |
| 8 | `PD0` | GPIO, timer complementary output. |
| 9 | `VDD` | Positive supply. |
| 10 | `PC0` | GPIO, timer output. |
| 11 | `PC1` | GPIO, I²C SDA, SPI NSS. |
| 12 | `PC2` | GPIO, I²C SCL, USART RTS. |
| 13 | `PC3` | GPIO, timer output. |
| 14 | `PC4` | GPIO, ADC2, clock output. |
| 15 | `PC5` | GPIO, SPI SCK. |
| 16 | `PC6` | GPIO, SPI MOSI. |
| 17 | `PC7` | GPIO, SPI MISO. |
| 18 | `PD1` | GPIO and single-wire `SWIO` programming/debug. |
| 19 | `PD2` | GPIO, ADC3, timer output. |
| 20 | `PD3` | GPIO, ADC4, timer output. |

## Power and programming

Place a ceramic decoupling capacitor close to `VDD` and `VSS`. Connect a WCH-compatible programmer to ground, the target supply reference, and `SWIO`. On TSSOP-20, `SWIO` is pin 18; on SOP-8, it shares pin 8 with other functions. Avoid hard-wiring that lead to circuitry that prevents the programmer from driving it.

The 20-pin package exposes dedicated SPI pins. The eight-pin package does not expose those same SPI data pins, so check package availability before planning a peripheral connection.
