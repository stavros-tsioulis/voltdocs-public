## Overview

The **1N5711** is an STMicroelectronics **small-signal Schottky diode** in an axial DO-35 package. Its low turn-on voltage and low capacitance suit VHF/UHF envelope detection and pulse circuits. The datasheet limits continuous forward current to **15 mA at 25 °C ambient** under its specified lead cooling condition, so it is not a power rectifier.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Repetitive peak reverse voltage, $V_{RRM}$ | 70 V | Absolute rating |
| Continuous forward current, $I_F$ | 15 mA | 25 °C ambient; infinite heatsink with 4 mm lead length |
| Maximum forward voltage, $V_F$ | 0.41 V | $I_F = 1$ mA, 25 °C ambient; pulsed test |
| Maximum forward voltage, $V_F$ | 1.0 V | $I_F = 15$ mA, 25 °C ambient; pulsed test |
| Maximum reverse leakage, $I_R$ | 0.2 µA | $V_R = 50$ V, 25 °C ambient; pulsed test |
| Maximum capacitance | 2 pF | $V_R = 0$ V, $f = 1$ MHz, 25 °C ambient |
| Power dissipation limit | 430 mW | 25 °C ambient; infinite heatsink with 4 mm lead length |

## Polarity and pinout

```pinout
ic
```

The **banded lead is the cathode**; the opposite lead is the anode. The pinout IDs identify functional terminals rather than footprint numbering.

## Detector connection

```text
RF input ── A |>| K ── detected node ── load/filter to ground
```

The diode rectifies the incoming signal. Choose the load and filter time constant for the modulation or pulse waveform, and account for source impedance and diode capacitance. The 0.41 V figure is a **maximum at 1 mA**, not a fixed threshold below which no signal can be detected.

## Design notes

- The 2 pF capacitance is a **zero-bias maximum** at 1 MHz; junction capacitance changes with reverse voltage.
- Schottky leakage rises with temperature and reverse bias. For high-impedance detector nodes, leakage can shift the output.
- The 70 V repetitive reverse rating is separate from the 15 mA forward-current limit and the conditional 430 mW power limit.

## Common mistakes

- **Using it like a 1 A rectifier.** Its continuous current limit is 15 mA under the stated condition.
- **Reversing the band.** The detector then rectifies the opposite polarity.
- **Assuming 0.41 V is a universal forward drop.** It is a limit measured at 1 mA and 25 °C.

## Source

- [STMicroelectronics 1N5711 datasheet](https://www.st.com/resource/en/datasheet/1n5711.pdf); values above apply to this manufacturer and its test conditions.
