# COM-07950 magnetic mini speaker

## Overview

SparkFun sells COM-07950 as a 12 mm PC-mount “mini speaker.” Its linked supplier datasheet identifies the CEM-1203(42) magnetic buzzer transducer. It is an **externally driven electromagnetic sounder**, not a piezo element and not a self-oscillating DC buzzer. Supply a square wave near 2 kHz to make a tone; different frequencies produce different notes with varying loudness.

## Quick reference

| Parameter | Value in SparkFun-linked CEM-1203(42) datasheet |
|---|---|
| Rated drive | 3.5 V<sub>0–p</sub> square wave at 2,048 Hz, 50% duty |
| Operating drive | 3.0–5.0 V<sub>0–p</sub> |
| Current | 35 mA maximum under rated test conditions |
| Sound output | 85 dB(A) minimum, 95 dB(A) typical at 10 cm under rated test conditions |
| Coil resistance | 42 Ω nominal |
| Body | Ø12 × 8.5 mm; two through-hole terminals |
| Operating temperature | −20 to +60 °C |

## Terminals and drive

The supplier drawing marks one terminal with a **+** symbol. Connect it toward the positive drive supply; connect the other terminal to a switching return. Inspect the mark on the received part rather than relying on a drawing orientation. A stationary DC voltage may click at turn-on but will not sustain a tone.

```text
3–5 V ── marked + [ COM-07950 sounder ] other lead ── low-side switch ── GND
                                                       ↑ square-wave control
```

SparkFun describes direct drive from a 5 V PIC in one demonstration. That example does not establish a safe current rating for every microcontroller. Check the controller's per-pin current limit before direct drive; a transistor driver is appropriate when the sounder's current could exceed it. The magnetic coil produces switching transients, so follow the supplier's driver example when choosing protection. The supplier datasheet does not recommend wave soldering.

## Sources

- [SparkFun COM-07950 product page](https://www.sparkfun.com/mini-speaker-pc-mount-12mm-2-048khz.html)
- [CEM-1203(42) datasheet linked from the SparkFun product page](https://cdn.sparkfun.com/datasheets/Components/General/cem-1203-42-.pdf)
