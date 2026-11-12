## Overview

A **USB panel-mount breakout** brings a USB port to an enclosure wall and exposes signals through a cable, small board, or secondary connector. Products exist with Type-A, Type-B, and Type-C mating faces. Some are passive extensions; others include CC resistors or active power-negotiation circuitry. The panel mount and secondary connector have no common pin numbering across products.

## Quick reference

| Connector face | Signals to check on the breakout |
|---|---|
| USB 2.0 Type-A or Type-B | VBUS, D−, D+, GND; shield treatment |
| USB Type-C | VBUS, GND, D+/D−, CC1/CC2, and any exposed SuperSpeed/SBU contacts |

A cable with a Type-C shell may expose only USB 2.0 signals. For example, Adafruit's six-wire Type-C panel cable exposes power, ground, D−, D+, CC1, and CC2 and includes CC pull-downs. Other breakout products have different wires or circuitry.

## Selection and wiring

Start with the required USB data speed, source/sink role, power mode, and enclosure cutout. Then select an assembly whose schematic and mechanical drawing meet those requirements. Trace or meter each secondary contact to the USB receptacle; do not infer order from wire colors or the number of pads. Keep the USB data pair and shield routing appropriate for the supported speed.

For Type-C, check the CC termination already fitted to the assembly before adding controller circuitry. For higher power or USB Power Delivery, use an assembly and controller explicitly rated for that role. Confirm mounting hole dimensions, panel thickness, strain relief, and connector orientation from the exact part.

## Sources

- [Adafruit Type-C panel-mount six-wire cable](https://www.adafruit.com/product/6153), example wire and CC assignments.
- [SparkFun USB-C breakout](https://www.sparkfun.com/sparkfun-usb-c-breakout-horizontal-with-headers.html), example signal breakout.
- [USB-IF USB Type-C specification](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf), receptacle interface contacts.
