## Overview

The **USBLC6-2SC6** is an STMicroelectronics ESD protection array in a **SOT23-6L** package. It protects two high-speed data lines, such as USB 2.0 D+ and D−, plus the VBUS rail. Each data line has two package pins so the signal can pass through the package footprint with a short protection path.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Protected data lines | 2 | Also protects VBUS |
| I/O-to-ground capacitance | 2.5 pF typ; 3.5 pF max | 1.65 V reverse bias, 25 °C |
| I/O-to-I/O capacitance | 1.2 pF typ; 1.7 pF max | 1.65 V reverse bias, 25 °C |
| Leakage current | 10 nA typ; 150 nA max | 5.25 V reverse bias, 25 °C |
| VBUS-to-GND breakdown | 6 V min | 1 mA, 25 °C |
| Clamping voltage, I/O to GND | 12 V typ | 1 A, 8/20 µs pulse |
| Clamping voltage, I/O to GND | 17 V typ | 5 A, 8/20 µs pulse |
| IEC 61000-4-2 level 4 | 8 kV contact; 15 kV air | Device-level compliance |

## Pin configuration

```pinout
ic
```

| Pin | Name | Connection |
|---|---|---|
| 1 | I/O 1 | First side of data line 1 |
| 2 | GND | Ground return |
| 3 | I/O 2 | First side of data line 2 |
| 4 | I/O 2 | Second side of data line 2 |
| 5 | VBUS | USB 5 V bus / positive protection rail |
| 6 | I/O 1 | Second side of data line 1 |

## USB connection

Route **D+** through pins **1 and 6**, and **D−** through pins **3 and 4** (or assign the two pairs oppositely). Connect pin **5** to VBUS and pin **2** to the ground plane. Place the array close to the external connector. Keep the line, VBUS, and ground connections short; trace inductance adds to the voltage seen by the protected controller during a fast ESD event.

The two pins in each I/O pair carry the **same data line**. They are not four independently protected channels. The clamping figures above are typical measurements for specified 8/20 µs pulses, not fixed voltages under every ESD waveform.

## Common mistakes

- **Treating the four I/O pins as four channels.** Pins 1/6 are one line and pins 3/4 are the other.
- **Leaving VBUS or GND floating.** These pins form the rail-to-rail surge path.
- **Routing long branches to the array.** Added inductance raises the transient voltage at the USB controller.

## Source

- [STMicroelectronics USBLC6-2 datasheet](https://www.st.com/resource/en/datasheet/usblc6-2.pdf); SC6 denotes the SOT23-6L variant.
