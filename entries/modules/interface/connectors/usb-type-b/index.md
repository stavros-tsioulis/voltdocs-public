## Overview

The **USB 2.0 Standard-B receptacle** is a four-contact connector commonly used on a printer, instrument, or development board. The four interface contacts are VBUS, D−, D+, and GND. The metal shell and mounting tabs are separate from these contacts; their PCB pads and treatment depend on the chosen connector.

## Quick reference

| Contact | Signal | Function |
|---:|---|---|
| 1 | VBUS | Nominal 5 V USB bus power |
| 2 | D− | Negative USB 2.0 data conductor |
| 3 | D+ | Positive USB 2.0 data conductor |
| 4 | GND | Bus-power and signal return |

## Design and wiring

A Standard-B receptacle normally occupies the **device/upstream** side of a USB 2.0 connection. Connect D+ and D− to the USB controller as a differential pair and follow its layout and ESD guidance. The allowed load or sourced current is determined by the USB power mode and connected equipment, not by the connector's shape.

Use the selected receptacle's manufacturer drawing to establish pad numbering, mounting-tab placement, and shell connection. A plug mating-face drawing and a receptacle PCB-footprint view are mirrored; do not transpose them directly. This page describes the four-contact USB 2.0 version; USB 3.x variants add contacts and need their own pinout.

## Sources

- [USB-IF USB 2.0 specification](https://www.usb.org/document-library/usb-20-specification), Standard-A and Standard-B connector assignments.
- [USB-IF cable and connector compliance updates](https://compliance.usb.org/index.asp?Format=Standard&UpdateFile=Cables+and+Connectors), four-contact requirement for standard A and B.
