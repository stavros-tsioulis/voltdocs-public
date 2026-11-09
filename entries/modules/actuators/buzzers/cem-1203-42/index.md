# CEM-1203(42) magnetic buzzer transducer

## Overview

The CEM-1203(42) is a two-pin magnetic sound transducer from Same Sky (formerly CUI Devices). It has **no built-in oscillator**. Drive its coil with a rectangular waveform to produce a tone; applying steady DC alone does not make a continuous beep. The same manufacturer's CEP-2260A is a different, self-oscillating piezo indicator.

## Quick reference

| Parameter | Value |
|---|---|
| Rated drive | 3.5 V<sub>0–p</sub>, 2,048 Hz square wave, 50% duty cycle |
| Operating drive range | 3.0–5.0 V<sub>0–p</sub> |
| Current consumption | 35 mA maximum at rated test drive |
| Sound pressure | 85 dB(A) minimum, 95 dB(A) typical at 10 cm under rated test drive |
| Coil resistance | 42 Ω typical, 36–48 Ω range |
| Body | Ø12.0 × 8.5 mm; through-hole pins |
| Operating temperature | −20 to +60 °C |

The sound-pressure numbers depend on the stated 3.5 V<sub>0–p</sub>, 2,048 Hz, 50% duty test waveform. They do not predict output at arbitrary PWM frequencies.

## Terminals and wiring

The manufacturer's mechanical drawing marks the positive terminal with a **+** sign. Connect that terminal to the positive side of the drive supply. The other terminal goes to the switched return. The pin IDs in the diagram identify the functional terminals; use the physical **+** mark to orient the real part.

```text
3–5 V supply ── marked + [ CEM-1203(42) ] other lead ── transistor ── ground
                                                    ↑
                                            2,048 Hz drive signal
```

The manufacturer's example uses a low-side transistor and a diode across the magnetic load to handle switching transients. Provide a suitable driver: the rated test current can reach 35 mA, which may exceed a microcontroller pin's safe drive capability. Size the transistor, diode, and supply for the circuit. Keep the voltage across the transducer within its specified operating range.

This part is **not recommended for wave soldering**. The datasheet gives hand-soldering temperature and time limits; check those before assembly. It is not specified as washable.

## Sources

- [Same Sky CEM-1203(42) datasheet, including terminal drawing and application circuit](https://www.sameskydevices.com/product/resource/cem-1203-42-.pdf)
- [Same Sky product page](https://www.sameskydevices.com/product/audio/buzzers/audio-transducers/cem-1203%2842%29)
