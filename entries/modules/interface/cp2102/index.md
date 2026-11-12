## Overview

The **CP2102-GM** connects a USB 2.0 full-speed host to an asynchronous UART. It integrates the USB transceiver, oscillator, programmable EEPROM, and a regulator that can supply 3.3 V from USB bus power. The UART supports hardware modem-control signals and baud rates up to 921,600 bps in the datasheet's electrical specification.

## Quick reference

| Parameter | Value |
|---|---|
| Package | 28-pin 5 × 5 mm QFN, plus exposed ground pad |
| `VDD` supply | 3.0–3.6 V; 3.3 V regulator output when bus powered |
| `REGIN` supply | 4.0–5.25 V for the internal regulator |
| USB interface | USB 2.0 full-speed, 12 Mb/s |
| UART baud rate | 300–921,600 bps in the listed supported rates |
| UART buffers | 576-byte receive; 640-byte transmit |
| Operating temperature | −40 to +85 °C |

## Pinout (QFN-28, top view)

The pin numbers below follow the package drawing in the Silicon Labs datasheet. The exposed pad connects to ground.

| Pin | Signal | Function |
|---|---|---|
| 1, 2 | `DCD`, `RI` | Active-low modem status inputs. |
| 3 | `GND` | Ground return. |
| 4, 5 | `D+`, `D-` | USB full-speed differential data pair. |
| 6 | `VDD` | 3.3 V supply input or regulator output, depending on power configuration. |
| 7 | `REGIN` | Regulator input from USB bus power. |
| 8 | `VBUS` | USB bus-voltage sense input. |
| 9 | `RST` | Active-low reset input and open-drain reset output. |
| 10, 13–22 | `NC` | No connection on CP2102. Pin 18 is used as `VPP` only on CP2109. |
| 11, 12 | `SUSPEND_N`, `SUSPEND` | Active-low and active-high USB suspend outputs. |
| 23, 24 | `CTS`, `RTS` | Active-low UART hardware flow-control input and output. |
| 25, 26 | `RXD`, `TXD` | UART receive input and transmit output. |
| 27, 28 | `DSR`, `DTR` | Active-low modem status input and output. |
| Exposed pad | `GND` | Solder to ground. |

## Connections

- For a USB bus-powered design, connect connector VBUS to `REGIN` and the `VBUS` sense pin; the regulator supplies `VDD`. Place the bypass capacitors close to the IC as shown in the datasheet's typical circuit.
- For a self-powered design, supply 3.0–3.6 V to `VDD` and follow the datasheet's regulator-bypass connection. `VBUS` still senses the USB host connection.
- Cross-connect UART data: CP2102 `TXD` to the target's receive input and CP2102 `RXD` to the target's transmit output. Add `RTS`/`CTS` only when hardware flow control is used.
- `DTR` and `RTS` are active-low outputs and can be used by a suitable external reset/boot circuit. Check the target board's required polarity and timing before connecting them directly.

The CP2102N is a separate family with its own datasheet and package pin mapping; use this pinout for **CP2102-GM** only.

Source: [Silicon Labs CP2102/9 datasheet](https://www.silabs.com/documents/public/data-sheets/CP2102-9.pdf).
