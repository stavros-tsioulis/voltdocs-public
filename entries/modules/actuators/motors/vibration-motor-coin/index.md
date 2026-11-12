## Overview

A **coin vibration motor** is a flat eccentric rotating mass (ERM) motor used for haptic alerts. This is a **two-lead brushed DC** device; voltage sets the rotation speed and vibration strength. The name covers many sizes and ratings. As a concrete example, Precision Microdrives **310-118.001** is 10 mm in diameter, 2.1 mm thick, and rated at 3 V.

## Quick reference

| Property | Value | Scope |
|---|---:|---|
| Motor type | Brushed ERM | Two electrical leads |
| Diameter and thickness | 10 mm × 2.1 mm | 310-118.001 example |
| Rated voltage | 3 V | 310-118.001 example |
| Maximum operating voltage | 3.3 V | 310-118.001 example |
| Maximum rated current | 90 mA | 310-118.001 example |
| Maximum start current | 120 mA | 310-118.001 example |
| Typical start voltage | 1.8 V | 310-118.001 example |

## Connections and use

Connect the two leads to a suitable supply through a transistor or motor-driver output. A microcontroller pin should control the driver, not carry motor current. Provide a current path for the motor's inductive turn-off transient as required by the driver circuit. Vibration amplitude depends on mounting and the mass being driven, so test the motor after it is attached to the product.

The positive and negative lead identities, allowable duty cycle, and adhesive or soldering limits depend on the selected part. Follow its drawing and datasheet; the lead names in this entry describe a representative two-wire connection.

## Sources

- [Precision Microdrives 310-118.001 product data](https://www.precisionmicrodrives.com/product/310-118-001-10mm-vibration-motor-2mm-type), dimensions and electrical figures.
- [Precision Microdrives vibration-motor comparison guide](https://www.precisionmicrodrives.com/ab-028), form-factor and drive discussion.
