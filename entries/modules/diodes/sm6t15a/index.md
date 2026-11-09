## Overview

The **SM6T15A** is an STMicroelectronics **unidirectional** transient voltage suppressor in an SMB surface-mount package. It is normally reverse biased across a positive supply or signal line. The part-number **15** corresponds to about **15 V nominal breakdown**; its specified maximum normal standoff is **12.8 V**.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Reverse standoff voltage, $V_{RM}$ | 12.8 V | Maximum normal reverse voltage |
| Breakdown voltage, $V_{BR}$ | 14.3–15.8 V | 1 mA, 25 °C |
| Maximum clamping voltage, $V_{CL}$ | 21.2 V | 28 A, 10/1000 µs pulse |
| Maximum clamping voltage, $V_{CL}$ | 27.2 V | 147 A, 8/20 µs pulse |
| Maximum leakage, $I_{RM}$ | 0.2 µA at 25 °C; 1 µA at 85 °C | At 12.8 V standoff |
| Peak pulse power | 600 W | 10/1000 µs pulse, initial junction at ambient |

## Polarity and connection

```pinout
ic
```

For a **positive rail**, connect the **cathode** to the line and the **anode** to ground. This leaves the TVS reverse biased during normal operation; a sufficiently high positive transient then drives it into avalanche. The A and K IDs in the pinout indicate functional terminals; check the actual package marking and footprint orientation during assembly.

```text
Positive rail ─────────── protected load
              │
             K│ SM6T15A
             A│
             GND
```

Place the TVS close to the surge entry point with a short ground return. The 600 W figure applies to a **10/1000 µs pulse**, not continuous dissipation. Clamping voltage depends on pulse current and waveform; make sure the protected circuit tolerates the voltage that remains at its input.

## Common mistakes

- **Selecting it for a 15 V continuous rail.** Its maximum standoff is 12.8 V, so a nominal 15 V rail could make it conduct in normal operation.
- **Swapping SM6T15A and SM6T15CA.** The A version is unidirectional; CA is bidirectional.
- **Using 600 W as a continuous power rating.** It is a short-pulse limit that changes with waveform and temperature.

## Source

- [STMicroelectronics SM6TxxA/SM6TxxCA datasheet](https://www.st.com/resource/en/datasheet/sm6t15a.pdf); SM6T15A/CA row applies to the electrical ratings, while the A suffix identifies the unidirectional version.
