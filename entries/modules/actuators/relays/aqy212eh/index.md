## Overview

The **Panasonic AQY212EH** is a four-pin, through-hole PhotoMOS relay with one **normally open (1 Form A)** solid-state output. An input LED optically controls the isolated MOSFET switch. The output can switch AC or DC loads, and it has no mechanical contact bounce. It does have finite on-resistance and off-state leakage.

## Quick reference

| Parameter | AQY212EH value | Meaning |
|---|---:|---|
| Recommended load voltage | Up to 48 V | Peak AC or DC, at 25 °C |
| Absolute maximum load voltage | 60 V | Peak AC or DC; not the design target |
| Continuous load current | 0.55 A | Observe temperature derating |
| On resistance | 0.85 Ω typical, 2.5 Ω maximum | At stated test conditions |
| Off-state leakage | 1 µA maximum | LED off |
| Recommended LED current | 5–30 mA | Use a series resistor or current driver |
| LED operate current | 3 mA maximum | Turn-on threshold, not a supply rating |
| I/O isolation withstand | 5,000 Vrms | Test rating, subject to PCB layout |

The output has **no overcurrent protection**. The 1.5 A peak-load figure applies only to a single 100 ms DC pulse under the manufacturer's stated conditions, not sustained operation.

## Pinout

```pinout
ic
```

| Pin | Function |
|---|---|
| 1 | Input LED anode (`LED+`) |
| 2 | Input LED cathode (`LED−`) |
| 3, 4 | Isolated, normally-open AC/DC output switch |

Current from pin 1 to pin 2 illuminates the LED and turns on the output between pins 3 and 4. Output polarity is not fixed for normal AC/DC switching. Keep the input circuit isolated from the output circuit unless the application intentionally joins them.

## Drive and load selection

Drive the LED through a resistor sized for the control voltage and the recommended **5–30 mA** input current. For example, a 5 V logic output with a roughly 1.1–1.3 V LED drop needs a resistor in the several-hundred-ohm range; verify current at the actual supply extremes. The maximum 50 mA LED forward-current rating is an absolute limit, not the preferred operating point. The LED reverse-voltage limit is 5 V.

```text
Logic output ── series resistor ── pin 1 LED+
Logic ground  ──────────────────── pin 2 LED−
Load source ── pin 4  AQY212EH  pin 3 ── load ── return
```

> [!WARNING]
> Check output voltage, current, power loss and ambient-temperature derating together. At 0.55 A and 2.5 Ω worst-case on-resistance, the output could dissipate about 0.76 W, exceeding the listed 0.5 W output dissipation limit; full current is therefore not valid under every worst-case combination. Account for off-state leakage when switching high-impedance loads.

Panasonic cautions that PCB routing beneath the input side can reduce achieved isolation after mounting. Follow the package layout and isolation guidance when the 5,000 Vrms rating matters.

## Sources

- [Panasonic AQY212EH product specifications](https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy212eh)
- [Panasonic GE 1 Form A PhotoMOS catalog](https://mediap.industry.panasonic.eu/assets/download-files/import/semi_eng_ge1a_aqy21_e_dip4.pdf)
