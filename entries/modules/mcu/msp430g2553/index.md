## Overview

The **MSP430G2553** is a 16-bit low-power microcontroller with 16 KB flash, 512 B RAM, two Timer_A modules, an eight-channel 10-bit ADC, a comparator, and USCI peripherals for UART, SPI, and I²C. Its digitally controlled oscillator can run up to 16 MHz, and the 20-pin versions expose 16 GPIO-capable pins. The device operates from 1.8–3.6 V.

## Quick reference

| Parameter | Value |
|---|---|
| Package shown | 20-pin PDIP (`IN20`) or TSSOP (`IPW20`), top view |
| Core / maximum clock | 16-bit MSP430 / 16 MHz |
| Flash / RAM | 16 KB / 512 B |
| Supply | 1.8–3.6 V |
| ADC | 10-bit, up to 200 ksps, A0–A7 |
| Timers | Two 16-bit Timer_A modules, three capture/compare channels each |
| Serial interfaces | USCI_A0 UART/SPI; USCI_B0 SPI/I²C |
| Programming | Spy-Bi-Wire on `RST/SBWTDIO` and `TEST/SBWTCK` |

## Pinout (20-pin PDIP/TSSOP, top view)

```text
              ┌──────────────────┐
       DVCC   │ 1             20 │ DVSS
       P1.0   │ 2             19 │ XIN/P2.6
       P1.1   │ 3             18 │ XOUT/P2.7
       P1.2   │ 4             17 │ TEST/SBWTCK
       P1.3   │ 5             16 │ RST/NMI/SBWTDIO
       P1.4   │ 6             15 │ P1.7
       P1.5   │ 7             14 │ P1.6
       P2.0   │ 8             13 │ P2.5
       P2.1   │ 9             12 │ P2.4
       P2.2   │10             11 │ P2.3
              └──────────────────┘
```

| Pins | Signal | Useful alternate functions |
|---|---|---|
| 1, 20 | `DVCC`, `DVSS` | 1.8–3.6 V supply and ground; bypass near the IC. |
| 2, 5 | `P1.0`, `P1.3` | ADC A0/A3, comparator inputs; P1.0 also ACLK/Timer0 clock, P1.3 also ADC clock/reference. |
| 3, 4 | `P1.1`, `P1.2` | USCI_A0 UART RX/TX or SPI SOMI/SIMO; ADC A1/A2; Timer0_A. |
| 6, 7 | `P1.4`, `P1.5` | USCI_B0 SPI STE/clock, USCI_A0 clock/STE; ADC A4/A5. |
| 8–13 | `P2.0`–`P2.5` | GPIO and Timer1_A capture/compare channels. |
| 14, 15 | `P1.6`, `P1.7` | USCI_B0 I²C SCL/SDA or SPI SOMI/SIMO; ADC A6/A7. |
| 16, 17 | `RST/NMI/SBWTDIO`, `TEST/SBWTCK` | Reset/NMI and two-wire programming/debug. |
| 18, 19 | `XOUT/P2.7`, `XIN/P2.6` | 32.768 kHz crystal pins or GPIO; P2.6 also has Timer0_A function. |

## Connections and setup

- Decouple `DVCC` to `DVSS` close to pins 1 and 20. Keep the supply and GPIO signals within the datasheet's 1.8–3.6 V operating range.
- For UART, connect `P1.1/UCA0RXD` to the other device's TX and `P1.2/UCA0TXD` to its RX. For I²C, use `P1.6/UCB0SCL` and `P1.7/UCB0SDA` with suitable pull-ups to the chosen I/O supply.
- For a 32.768 kHz crystal, connect it across `XIN/P2.6` (pin 19) and `XOUT/P2.7` (pin 18) with the load network specified for the crystal and clock configuration. Those pins can serve as GPIO when the crystal oscillator is unused.
- Expose `RST/SBWTDIO` (pin 16), `TEST/SBWTCK` (pin 17), supply, and ground for Spy-Bi-Wire programming. Avoid a large reset-filter capacitor that would distort the debug data signal.

The 32-pin QFN and 28-pin TSSOP variants have different physical pin numbers; use their package diagrams in the TI datasheet rather than this 20-pin map.

Source: [Texas Instruments MSP430G2x53/G2x13 datasheet](https://www.ti.com/lit/ds/symlink/msp430g2553.pdf).
