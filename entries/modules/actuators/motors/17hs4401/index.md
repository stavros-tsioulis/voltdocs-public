## Overview

The **MotionKing 17HS4401** (current code **17H2A4417**) is a four-wire, two-phase NEMA 17 hybrid stepper motor. MotionKing specifies a 40 mm motor length, 1.8° full step angle, 1.7 A rated current per phase, and at least 40 N·cm holding torque. The model number is used by other suppliers; confirm the nameplate and winding data before applying MotionKing's figures.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Full step angle | 1.8° | 200 full steps per revolution |
| Rated phase current | 1.7 A | MotionKing 17HS4401 |
| Phase resistance | 1.5 Ω | MotionKing 17HS4401 |
| Phase inductance | 2.8 mH | MotionKing 17HS4401 |
| Holding torque | 40 N·cm minimum | At rated current |
| Motor length | 40 mm | Four-lead model |
| Frame | NEMA 17 / 42 mm class | Verify mount drawing |

## Wiring and driver

The four leads form two separate coils. The logical terminals **A1/A2** are one coil and **B1/B2** are the other; these are not physical pin numbers or guaranteed wire colors. Find each pair with an ohmmeter, then connect the pairs to a bipolar current-limited stepper driver. Set the phase-current limit to the motor's rated value or lower and verify temperature in the actual mount. A DC supply voltage by itself is not a speed or current setting; the driver controls winding current.

The 17HS4401 is a particular winding and body length. Other NEMA 17 codes such as 17HS8401 have different torque, resistance, and dimensions, so they should not inherit this row's ratings.

## Sources

- [MotionKing 17H2A stepper motor product table](https://www.motionking.com/Products/Hybrid_Stepper_Motors/2-phase/17H2A_Stepper_Motor_42mm_1.8degree.htm), 17HS4401 row and frame family.
