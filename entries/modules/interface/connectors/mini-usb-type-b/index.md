## Overview

A **USB 2.0 Mini-B receptacle** is a five-contact device connector used on older cameras, instruments, and development boards. Its contact names are VBUS, D−, D+, ID, and GND. The connector shell and hold-down tabs are separate from these five interface contacts, and their PCB pad layout depends on the exact manufacturer part.

## Quick reference

| Contact | Signal | Function |
|---:|---|---|
| 1 | VBUS | USB bus power, nominally 5 V |
| 2 | D− | Negative USB 2.0 data conductor |
| 3 | D+ | Positive USB 2.0 data conductor |
| 4 | ID | Mini-USB identification contact; ordinary Mini-B device wiring leaves it unused unless a specified function requires it |
| 5 | GND | Power and signal return |

## Design and wiring

Connect D+ and D− to the USB transceiver as a matched pair, with the layout and protection required by the controller and application. Treat VBUS as a bus-power input or sense node according to the product architecture. Charging or available current depends on the negotiated USB mode and power source, not just the connector shape.

Verify contact order from the selected **receptacle** drawing before laying out a PCB; a plug's mating-face view is mirrored. The shell's connection to board ground or chassis is a design decision, and a connector's mounting tabs are not extra USB data contacts. Mini-B and Micro-B are mechanically different, despite sharing these five signal names.

## Sources

- [USB-IF Type-C specification, Mini-B cable assembly table](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf), Mini-B contact-to-signal mapping.
- [USB-IF connector compliance updates](https://compliance.usb.org/index.asp?Format=Standard&UpdateFile=Cables+and+Connectors), five-contact requirement and ID behavior.
