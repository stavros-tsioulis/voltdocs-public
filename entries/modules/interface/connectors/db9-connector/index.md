## Overview

The commonly named **DB9** serial connector is mechanically a **DE-9**, a nine-contact D-sub shell. This entry gives the conventional **RS-232 DTE** signal assignment used by a PC-style serial port. The shell and contact count do not guarantee RS-232: CAN, custom CNC controls, and other systems can reuse a DE-9 with different wiring and voltages.

## RS-232 DTE quick reference

| Contact | Signal | Direction at DTE | Meaning |
|---:|---|---|---|
| 1 | DCD | Input | Data carrier detect |
| 2 | RXD | Input | Received serial data |
| 3 | TXD | Output | Transmitted serial data |
| 4 | DTR | Output | Data terminal ready |
| 5 | GND | Return | Signal ground |
| 6 | DSR | Input | Data set ready |
| 7 | RTS | Output | Request to send |
| 8 | CTS | Input | Clear to send |
| 9 | RI | Input | Ring indicator |

## Wiring and selection

For a basic PC-style DTE connection, connect TXD to the other device's receive input, RXD to its transmit output, and provide a common signal return. A straight-through cable suits a DTE-to-DCE pairing; connecting two DTE ports usually calls for a null-modem crossover. Hardware-flow-control lines are needed only when the chosen equipment and software use them.

RS-232 signal levels require an RS-232 transceiver. Do not connect a microcontroller's logic-level UART pins directly to a true RS-232 port. Check whether the connector is male or female, inspect the contact numbers on its drawing, and remember that mating-face and solder-side views are mirrored. The metal shell is a separate shield or chassis connection, not contact 5.

## Sources

- [FTDI UT232R RS-232 adapter datasheet](https://www.ftdichip.com/Support/Documents/DataSheets/Cables/DS_UT232R-500.pdf), conventional nine-contact DTE pinout and signal directions.
- [National Instruments serial connector mapping](https://www.ni.com/en/support/documentation/supplemental/18/converting-an-rj50-serial-connector-to-db9-or-db25.html), DE-9 serial assignments and interface alternatives.
