## Overview

The **TSAL6200** is a Vishay 940 nm infrared emitting diode in a 5 mm T-1¾ through-hole body. It is intended for IR links, remote transmitters, and optical sensing. The dark blue-gray package emits infrared light that may not be visible to the eye; confirm operation with a suitable IR receiver or instrument. This page describes the exact Vishay part, not every generic 940 nm LED.

## Quick reference

| Parameter | Value |
|---|---|
| Peak wavelength | 940 nm at 100 mA |
| Half-intensity angle | ±17° |
| Radiant intensity | 72 mW/sr typical at 100 mA, measured with a 20 ms pulse |
| Forward voltage | 1.35 V typical, 1.6 V maximum at 100 mA with a 20 ms pulse |
| Maximum continuous forward current | 100 mA at 25 °C, with derating above about 60 °C |
| Maximum power dissipation | 160 mW at 25 °C |
| Reverse-voltage limit | 5 V |
| Package | 5 mm T-1¾, two through-hole leads on a nominal 2.54 mm pitch |

## Polarity and drive

The anode **A** is the positive-side lead and cathode **C/K** is the negative-side lead. Vishay marks both in the package drawing; verify the physical orientation before PCB layout. Use a resistor or regulated current driver in series. A microcontroller pin should control a transistor driver when the intended IR current exceeds that GPIO's rating.

For example, at a 5 V supply and a 100 mA design target, the *typical* forward voltage gives `(5 − 1.35) / 0.1 ≈ 36.5 Ω`. A **39 Ω** resistor is a starting value, but calculate current using supply and LED voltage tolerances, resistor power, pulse duty cycle, and the driver voltage drop. At 100 mA, the resistor may dissipate roughly 0.37 W; use an appropriate power rating. Keep the LED within both the current and 160 mW dissipation limits.

## Pulse and optical notes

The datasheet permits higher **short pulses** only under specified pulse-width and duty-cycle conditions. Its 1.5 A surge figure is for a 100 µs event and is not a repetitive drive setting. The 72 mW/sr optical value is a directional radiant-intensity measurement, not a visible brightness rating. Pair the 940 nm emitter with a receiver whose spectral response and modulation method match the application.

## Source

- [Vishay TSAL6200 datasheet](https://www.vishay.com/docs/81010/tsal6200.pdf), package drawing, electrical and optical values, derating, and pulse-current limits.
