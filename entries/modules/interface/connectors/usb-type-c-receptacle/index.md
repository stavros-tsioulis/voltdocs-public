## Overview

A **USB Type-C receptacle** has a reversible, two-row interface with 24 contact positions (A1–A12 and B1–B12). The contacts support USB 2.0 data, two sets of SuperSpeed transmit and receive pairs, configuration-channel detection, sideband use, VBUS, and ground. A 24-contact receptacle does not itself guarantee USB 3.x, USB4, video, or Power Delivery support; the electronics and cable must implement the relevant functions.

## Quick reference

| Contacts | Signals | Purpose |
|---|---|---|
| A1, A12, B1, B12 | GND | Ground return |
| A4, A9, B4, B9 | VBUS | Bus power |
| A5, B5 | CC1, CC2 | Attach, orientation, role, and advertised current detection |
| A6, B6 | Dp1, Dp2 | USB 2.0 D+ on either orientation |
| A7, B7 | Dn1, Dn2 | USB 2.0 D− on either orientation |
| A2–A3, B2–B3 | TX pairs | SuperSpeed transmit lanes |
| A10–A11, B10–B11 | RX pairs | SuperSpeed receive lanes |
| A8, B8 | SBU1, SBU2 | Sideband functions when supported |

## Design and wiring

The **CC1/CC2** circuit establishes attachment and plug orientation. A sink uses Rd terminations; a source advertises with Rp. Use a compliant Type-C or Power Delivery controller for the intended source, sink, or dual-role behavior. VBUS availability and current depend on the resulting connection and negotiated power mode.

For a USB 2.0-only design, the two D+ contacts and the two D− contacts serve the two possible plug orientations. Follow the USB-IF rules for connecting them near the receptacle and keep stubs short. SuperSpeed and SBU contacts may be unused when those functions are absent, but keep CC handling correct. The USB-IF specification also defines a reduced-contact receptacle interface for USB 2.0-only support; use that pin list if the selected physical connector omits contacts.

This pinout names the **receptacle interface contacts**, not a universal PCB footprint. Check the actual connector datasheet for pad numbering, shell tabs, mechanical dimensions, and whether it is a full-featured or reduced-contact version. The plug mating-face view is mirrored relative to a receptacle footprint.

## Sources

- [USB-IF USB Type-C Cable and Connector Specification, Table 3-4 and Table 3-5](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf), full and USB 2.0-only receptacle assignments and CC behavior.
