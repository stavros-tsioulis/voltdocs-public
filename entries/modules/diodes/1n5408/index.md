## Overview

The **1N5408** is a standard recovery silicon rectifier in an axial package. Its onsemi rating is **1000 V peak repetitive reverse voltage** and **3 A average rectified forward current** under the specified mounting and temperature conditions. The band on the package marks the cathode.

Use it where the circuit's reverse voltage, forward current, surge current, and switching speed fit those limits. The current rating is not independent of cooling: the datasheet specifies 3 A at 105 °C lead temperature with 1/2 in leads and a single-phase resistive load.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Peak repetitive reverse voltage, $V_{RRM}$ | 1000 V | Also DC blocking voltage |
| Average rectified forward current, $I_O$ | 3 A | 3 A at 105 °C lead temperature with 1/2 in leads and a single-phase resistive load |
| One-cycle forward surge current, $I_{FSM}$ | 200 A | Non-repetitive half-sine-wave surge |
| Maximum forward voltage, $V_F$ | 1 V | $I_F = 3$ A, 25 °C |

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

This is a standard-recovery rectifier. The cited datasheet does not give a reverse-recovery-time limit, so do not select it for a fast switching stage without a separate recovery specification.

For capacitive loads, the datasheet says to derate the average current by 20%.
The 200 A surge rating is for one non-repetitive event, not a continuous current rating. Estimate forward loss from the actual waveform and use the manufacturer's derating curves for the assembly's lead length, copper area, and temperature.

## Common mistakes

- **Reversing the band.** For series positive-supply protection, the banded cathode faces the load. For a flyback diode across a positive-fed coil, it faces the positive rail.
- **Comparing only the reverse-voltage number.** Check current, package, forward drop, and recovery behavior when substituting another rectifier.
- **Treating the surge rating as continuous current.** The one-cycle value is far above the thermally limited average rating.

## Notes

- Source: [onsemi 1N5408 family datasheet](https://www.onsemi.com/pdf/datasheet/1n5400-d.pdf). The values here apply to the onsemi device and the stated test conditions; verify a different vendor's datasheet before substitution.
