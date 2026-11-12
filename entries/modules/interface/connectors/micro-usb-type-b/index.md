## Overview

A **USB 2.0 Micro-B receptacle** is a five-contact connector normally used on a USB device or charging input. The five standardized contact functions are VBUS, D−, D+, ID, and GND. The metal shell and mounting tabs are additional mechanical or shield connections whose PCB pad numbers vary by connector manufacturer. This entry describes the interface contacts, not one vendor's land pattern.

## Quick reference

| Contact | Signal | Function |
|---:|---|---|
| 1 | VBUS | USB bus power, nominally 5 V |
| 2 | D− | Negative USB 2.0 data conductor |
| 3 | D+ | Positive USB 2.0 data conductor |
| 4 | ID | On-The-Go identification; leave open for ordinary Micro-B device use unless the design specifies otherwise |
| 5 | GND | Power and signal return |

## Design and wiring

Route D+ and D− as a matched USB differential pair using the board and transceiver guidance. Place ESD protection where the design requires it and keep the connector-to-protection path short. Provide a suitable VBUS input path and follow the device controller's rules for VBUS sensing and power draw; the presence of a Micro-B connector alone does not authorize a particular charging current.

**Pin 4 is a real contact.** A four-pad breakout that exposes only VBUS, D−, D+, and GND has omitted the ID signal from the breakout, not from the connector. Check the exact receptacle's drawing before assigning PCB pad numbers or shell tabs; plug and receptacle views mirror one another. Do not assume the shell is internally tied to pin 5.

## Sources

- [USB-IF Battery Charging 1.2 compliance document](https://www.usb.org/sites/default/files/USB_Battery_Charging_1.2.pdf), Micro-B contact numbering and signals.
- [USB-IF connector compliance updates](https://compliance.usb.org/index.asp?Format=Standard&UpdateFile=Cables+and+Connectors), five-contact requirement and ID behavior.
