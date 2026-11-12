## Overview

A **DB-25** is a 25-contact D-sub connector. This entry documents the **female PC parallel-port** assignment used for SPP/ECP printer-style signals and often adapted by older CNC controllers. A DB-25 shell alone does not define the protocol: serial equipment and proprietary breakout boards can use the same connector with different signals.

## PC parallel-port quick reference

| Contacts | SPP/ECP function | Direction at host |
|---|---|---|
| 1 | −STROBE | Output |
| 2–9 | DATA0–DATA7 | Bidirectional in supported modes |
| 10 | −ACK | Input |
| 11 | BUSY | Input |
| 12 | PE / paper end | Input |
| 13 | SLCT / select | Input |
| 14 | −AUTO FD | Output |
| 15 | −ERROR | Input |
| 16 | −INIT | Output |
| 17 | −SLCT IN | Output |
| 18–25 | Signal ground | Return |

## Wiring and selection

Pins 2–9 form an eight-bit data bus on a conventional PC port. Control and status lines have different directions, and a leading minus sign denotes an active-low signal. Parallel-port operating mode can change a contact's role; for example, pin 1 is **−WRITE** in EPP mode. Confirm the mode and the host or controller manual before treating a signal as an output or input.

On CNC breakouts, the vendor may assign step, direction, limit, and enable signals to selected DB-25 contacts. Use that board's mapping and voltage levels rather than this PC printer-port table. Also check the exact connector's male/female contact numbering and solder-side view before wiring a cable; those views are mirrored. The shell is separate from the signal-ground contacts.

## Sources

- [IBM Netfinity parallel-port connector table](https://www.ibm.com/support/pages/parallel-port-netfinity-7100), SPP/ECP and EPP pin assignments.
- [Microchip AVR325 application note](https://ww1.microchip.com/downloads/en/AppNotes/doc2506.pdf), PC DB-25 EPP data and ground mapping.
