## Overview

The **1N4937** is a fast recovery silicon rectifier in an axial package. Its onsemi rating is **600 V peak repetitive reverse voltage** and **1 A average rectified forward current** under the specified mounting and temperature conditions. The band on the package marks the cathode.

Use it where the circuit's reverse voltage, forward current, surge current, and switching speed fit those limits. The current rating is not independent of cooling: the datasheet specifies 1 A at 75 °C ambient with a single-phase resistive load.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Peak repetitive reverse voltage, $V_{RRM}$ | 600 V | Also DC blocking voltage |
| RMS reverse voltage, $V_{R(RMS)}$ | 420 V | Datasheet rating |
| Average rectified forward current, $I_O$ | 1 A | 1 A at 75 °C ambient with a single-phase resistive load |
| One-cycle forward surge current, $I_{FSM}$ | 30 A | Non-repetitive half-sine-wave surge |
| Maximum forward voltage, $V_F$ | 1.2 V | $I_F = 1$ A, 25 °C |
| Maximum reverse recovery time, $t_{rr}$ | 200 ns | At $I_F = 1$ A to $V_R = 30$ V for 1N493x; see datasheet for UF400x test circuit |

## Polarity and pinout

```pinout
ic
```

| Lead | Name | Description |
|---|---|---|
| Pin 1 | Cathode (`K`) | Banded end of the axial body |
| Pin 2 | Anode (`A`) | Unbanded end |

Forward conventional current enters the anode and leaves through the cathode. In reverse bias the diode blocks current up to its specified voltage, apart from leakage. In the interactive pinout, pin 1 labels the banded cathode and pin 2 labels the anode.

## Connection examples

**Series polarity protection:** Put the anode at the positive supply input and the cathode toward the load. Correct polarity conducts through the diode; a reversed supply is blocked. The forward drop reduces the load voltage and dissipates heat.

**Freewheel path for a DC coil:** Connect the cathode to the coil's positive rail and the anode to its switched low-side node. The diode is reverse biased during normal drive and carries coil current when the switch opens. This can slow mechanical release, so check timing if it matters.

## Switching and thermal notes

The specified maximum reverse-recovery time is **200 ns** at the test conditions in the onsemi datasheet. Check current, voltage, and thermal behavior for the actual switching waveform; a recovery-time number alone does not guarantee a good fit.

For capacitive loads, the datasheet says to derate the average current by 20%.
The 30 A surge rating is for one non-repetitive event, not a continuous current rating. Estimate forward loss from the actual waveform and use the manufacturer's derating curves for the assembly's lead length, copper area, and temperature.

## Common mistakes

- **Reversing the band.** For series positive-supply protection, the banded cathode faces the load. For a flyback diode across a positive-fed coil, it faces the positive rail.
- **Comparing only the reverse-voltage number.** Check current, package, forward drop, and recovery behavior when substituting another rectifier.
- **Treating the surge rating as continuous current.** The one-cycle value is far above the thermally limited average rating.

## Notes

- Source: [onsemi 1N4937 family datasheet](https://www.onsemi.com/pdf/datasheet/1n4933-d.pdf). The values here apply to the onsemi device and the stated test conditions; verify a different vendor's datasheet before substitution.
