## Overview

The Kingbright **L-7113QBC-D** is a blue InGaN indicator LED in a water-clear 5 mm through-hole package. Its 20° viewing angle concentrates light into a narrow beam. The circuit must limit its current.

## Quick reference

| Parameter | Value |
|---|---|
| Dominant wavelength | 465 nm typical at 20 mA |
| Luminous intensity | 3100 mcd minimum, 4500 mcd typical at 20 mA |
| Forward voltage | 3.3 V typical, 4.0 V maximum at 20 mA |
| Maximum DC forward current | 30 mA at 25 °C; derate at higher temperatures |
| Maximum reverse voltage | 5 V |
| Operating temperature | −40 °C to +85 °C |

## Wiring and polarity

Connect the **anode (A)** toward the positive supply through a series resistor and the **cathode (K)** toward the return. Identify the cathode using the manufacturer's package drawing before soldering; trimmed leads may have equal length. The 3.3 V typical forward voltage is a measurement at 20 mA, not a supply voltage.

For a 5 V supply and a 10 mA design target, `(5 V − 3.3 V) / 0.010 A` gives 170 Ω. A 180 Ω resistor yields approximately 9 mA at the typical forward voltage. Recalculate using supply tolerance and the LED's actual voltage range; the 30 mA rating is an absolute maximum, not a design target. If driven from a GPIO, also check its current rating.

## Handling

Kingbright warns that electrostatic discharge and power surges can damage this LED. Follow normal ESD precautions, avoid reverse bias beyond 5 V, and check the package drawing for hole spacing and lead-bending limits.

## Source

- [Kingbright L-7113QBC-D datasheet, V.28B](https://www.kingbright.com/attachments/file/psearch/000/00/00/L-7113QBC-D%28Ver.28B%29.pdf).
