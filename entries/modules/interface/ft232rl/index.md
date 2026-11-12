## Overview

The **FT232RL** bridges a USB 2.0 full-speed connection to a UART with modem-control and hardware-flow-control lines. It integrates a clock generator, USB termination resistors, a 3.3 V regulator, and a 1,024-bit EEPROM for USB descriptors and CBUS configuration. The FT232RL uses a 28-pin SSOP; the related FT232RQ uses a different 32-pin QFN pinout.

## Quick reference

| Parameter | Value |
|---|---|
| Package | 28-pin SSOP (FT232RL) |
| `VCC` with internal oscillator | 4.0–5.25 V |
| `VCCIO` | 1.8–5.25 V; sets UART and CBUS logic levels |
| `3V3OUT` | 3.3 V regulator output, up to 50 mA external load |
| USB | USB 2.0 full-speed, 12 Mb/s |
| UART | 300 baud to 3 Mbaud at TTL levels |
| Buffers | 128-byte receive, 256-byte transmit |
| Operating temperature | −40 to +85 °C |

## Pinout (SSOP-28, top view)

```text
           ┌────────────────┐
      TXD  │ 1           28 │ OSCO
     DTR#  │ 2           27 │ OSCI
     RTS#  │ 3           26 │ TEST
    VCCIO  │ 4           25 │ AGND
      RXD  │ 5           24 │ NC
      RI#  │ 6           23 │ CBUS0
      GND  │ 7           22 │ CBUS1
       NC  │ 8           21 │ GND
     DSR#  │ 9           20 │ VCC
     DCD#  │10           19 │ RESET#
     CTS#  │11           18 │ GND
    CBUS4  │12           17 │ 3V3OUT
    CBUS2  │13           16 │ USBDM
    CBUS3  │14           15 │ USBDP
           └────────────────┘
```

| Pin(s) | Signal | Function |
|---|---|---|
| 1, 5 | `TXD`, `RXD` | UART output and input; cross-connect to the target UART. |
| 2, 3 | `DTR#`, `RTS#` | Active-low modem and flow-control outputs. |
| 6, 9–11 | `RI#`, `DSR#`, `DCD#`, `CTS#` | Active-low modem and flow-control inputs. |
| 4 | `VCCIO` | UART and CBUS I/O voltage supply. |
| 7, 18, 21, 25 | `GND`, `AGND` | Ground pins. |
| 8, 24 | `NC` | No connection. |
| 12–14, 22–23 | `CBUS4`, `CBUS2`, `CBUS3`, `CBUS1`, `CBUS0` | EEPROM-configurable control/status pins. |
| 15, 16 | `USBDP`, `USBDM` | USB D+ and D−. |
| 17 | `3V3OUT` | Internal regulator output; decouple with 100 nF. |
| 19 | `RESET#` | Active-low external reset input. |
| 20 | `VCC` | Core supply input. |
| 26 | `TEST` | Tie to ground for normal operation. |
| 27, 28 | `OSCI`, `OSCO` | Optional external 12 MHz oscillator pins. |

## Wiring notes

- For a typical USB bus-powered design using the internal oscillator, apply USB 5 V to `VCC` and connect `VCCIO` to `VCC` for 5 V UART levels or to `3V3OUT` for 3.3 V levels. Bypass `VCC` and `3V3OUT` as shown in the FTDI application circuits.
- `VCCIO` may be supplied separately for lower logic levels, but it must be powered from the same source as `VCC` in a bus-powered design. Do not leave it open.
- Connect `TEST` to ground. Leave `OSCI` and `OSCO` open when the internal oscillator is used. The 3.3 V core-supply option requires an external oscillator.
- `CBUS` functions can be changed in the internal EEPROM. The defaults include transmit/receive LED outputs, RS-485 transmit enable, power enable, and sleep indication; check the actual programmed configuration before relying on a CBUS pin.

Source: [FTDI FT232R datasheet](https://ftdichip.cn/Support/Documents/DataSheets/ICs/DS_FT232R.pdf).
