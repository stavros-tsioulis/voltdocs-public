## Overview

The **CH552G** is an enhanced 8-bit E8051 microcontroller in a 16-pin SOP package. It has 16 KB of program memory, 1,280 bytes of RAM, 128 bytes of DataFlash, two UARTs, SPI, timers, PWM, an 8-bit ADC, touch sensing, and a USB 2.0 full/low-speed **device** controller. It can use an internal clock, so a crystal is not required for typical USB device designs.

## Quick reference

| Parameter | Value |
|---|---|
| Package | SOP-16 (CH552G) |
| Core / clock | Enhanced E8051, up to 24 MHz under the specified supply conditions |
| Program memory | 16 KB total; commonly partitioned as 14 KB application plus 2 KB ISP bootloader |
| RAM / DataFlash | 256 B internal RAM + 1 KB xRAM / 128 B DataFlash |
| Supply | 2.8–5 V; connect `V33` according to the supply range |
| USB | USB 2.0 full/low-speed device, D+ on pin 12 and D− on pin 13 |
| SOP-16 analog/touch pins | Four ADC channels (AIN0–AIN3); five bonded-out touch inputs (TIN1–TIN5) |

## Pinout (SOP-16, top view)

```text
                ┌───────────────┐
        P3.2    │ 1          16 │ V33
        P1.4    │ 2          15 │ VCC
        P1.5    │ 3          14 │ GND
        P1.6    │ 4          13 │ P3.7/UDM (D−)
        P1.7    │ 5          12 │ P3.6/UDP (D+)
         RST    │ 6          11 │ P3.4
        P3.1    │ 7          10 │ P3.3
        P3.0    │ 8           9 │ P1.1
                └───────────────┘
```

| Pin | Signal | Main alternate functions |
|---|---|---|
| 1 | `P3.2` | `INT0`, `TXD1_`, `VBUS1`, `AIN3` |
| 2 | `P1.4` | SPI `SCS`, `AIN1`, touch `TIN2`, `UCC1` |
| 3 | `P1.5` | SPI `MOSI`, `PWM1`, `AIN2`, touch `TIN3`, `UCC2` |
| 4 | `P1.6` | SPI `MISO`, `RXD1`, touch `TIN4` |
| 5 | `P1.7` | SPI `SCK`, `TXD1`, touch `TIN5` |
| 6 | `RST` | Active-high external reset, internal pull-down |
| 7, 8 | `P3.1`, `P3.0` | UART0 `TXD` and `RXD`; inverted PWM outputs |
| 9 | `P1.1` | `AIN0`, touch `TIN1`, `VBUS2`, Timer2 functions |
| 10, 11 | `P3.3`, `P3.4` | `INT1`; `PWM2`, `RXD1_`, `T0` |
| 12, 13 | `P3.6/UDP`, `P3.7/UDM` | USB D+ and D− device data |
| 14 | `GND` | Ground |
| 15 | `VCC` | Main supply input |
| 16 | `V33` | Internal USB supply or 3.3 V regulator output |

## Minimal USB device wiring

- Connect USB D+ to **pin 12** and D− to **pin 13**. WCH specifies that the USB pins should connect without external series resistors when used for USB.
- Connect USB ground to **pin 14**. For a 5 V bus-powered design, connect VBUS to **pin 15 (`VCC`)** and place at least 100 nF from `VCC` to ground. Place at least 100 nF from **pin 16 (`V33`)** to ground; it is the internal regulator's 3.3 V output in this mode.
- When `VCC` is below 3.6 V, connect **pin 16 (`V33`)** directly to `VCC`, and decouple both pins to ground. Follow the datasheet's supply-dependent clock limits.
- The reset input on pin 6 is active high and has an internal pull-down. The USB ISP bootloader occupies program flash when present; confirm the device's bootloader configuration before relying on a particular entry method.

The CH552T and CH552E use different package maps. The CH551G also differs in features; this page and pinout are for **CH552G**.

Source: [WCH CH552 datasheet](https://cdn-learn.adafruit.com/assets/assets/000/129/847/original/CH552DS1.PDF?1715004485=).
