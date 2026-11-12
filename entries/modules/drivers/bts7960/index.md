## Overview

The **BTS7960** is an Infineon high-current **half-bridge**. It integrates a high-side P-channel switch, a low-side N-channel switch, gate control, current sensing, and protection. One IC drives one motor terminal; two ICs can form a full H-bridge. The commonly sold IBT-2 board contains two half-bridges, but its header labels and supporting circuitry belong to the board design, not to the seven-lead IC.

The [Infineon datasheet](https://www.infineon.com/assets/row/public/documents/10/57/infineon-bts7960-ds-en.pdf) specifies the 6–27 V operating supply and the pin assignment below. The 43 A figure is a typical current-limit threshold, not a guaranteed continuous motor current; thermal design determines usable sustained current.

## Pinout (BTS7960B P-TO-263-7, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `GND` | Device ground and low-side current return. |
| 2 | `IN` | Logic input selecting the high-side or low-side switch. |
| 3 | `INH` | Inhibit input; low places the device in sleep mode. |
| 4 | `OUT` | Half-bridge power output. |
| 5 | `SR` | Slew-rate setting; connect a resistor to ground. |
| 6 | `IS` | Current-sense and diagnostic output. |
| 7 | `VS` | Power supply input. |
| 8 (tab) | `OUT` | Metal tab electrically connected to the power output. |

The P-TO-220-7 version uses the same signal numbers but a different package shape. Check the top-view drawing for the selected package when laying out a board.

## Using the half-bridge

Drive `INH` high for normal operation. `IN` then chooses which internal switch connects `OUT` to `VS` or `GND`. Use `IN` for PWM control within the datasheet's switching limits. A resistor from `SR` to ground adjusts switching slew rate; select it using Infineon's guidance to balance switching loss and electrical noise.

`IS` provides a current-related signal during high-side operation and a diagnostic indication for faults. Its interpretation depends on the operating state, so use the datasheet's current-sense and diagnosis tables before converting it to amperes. Place supply bypass capacitors close to `VS` and `GND`, and size the copper and heat path for the expected motor current.

On an IBT-2 board, labels such as `RPWM`, `LPWM`, `R_EN`, and `L_EN` are **module** header names. They do not replace the IC pin numbers above. Confirm the board's schematic or trace routing before wiring a particular module revision.
