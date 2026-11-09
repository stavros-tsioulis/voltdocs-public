## Overview

The **SMCJ24A** is a **unidirectional transient voltage suppressor (TVS)** in a SMC (DO-214AB) surface mount package. The Littelfuse table specifies **24 V maximum reverse standoff voltage**, **26.7–29.5 V breakdown** at **1 mA**, and **38.9 V maximum clamp** at a **38.6 A** peak pulse current. Its **1500 W** pulse power class is measured with a 10/1000 µs waveform at 25 °C initial temperature.

Place it across the line to be protected so normal voltage stays below the standoff rating. The clamping voltage is the voltage across the TVS during the specified surge test; it is higher than both standoff and breakdown voltage. Confirm the downstream circuit can tolerate that clamping level and that the expected surge fits the pulse energy and current ratings.

## Quick reference

| Parameter | Rating | Test or meaning |
|---|---:|---|
| Maximum reverse standoff, $V_{RWM}$ | 24 V | Normal sustained line voltage limit |
| Breakdown voltage, $V_{BR}$ | 26.7–29.5 V | At $I_T = 1$ mA, 25 °C |
| Maximum clamping voltage, $V_C$ | 38.9 V | At $I_{PP} = 38.6$ A |
| Maximum peak pulse current, $I_{PP}$ | 38.6 A | 10/1000 µs non-repetitive pulse |
| Peak pulse power class, $P_{PPM}$ | 1500 W | 10/1000 µs pulse at 25 °C initial temperature |
| Maximum reverse leakage | 1 µA | At $V_{RWM} = 24$ V |

## Polarity and pinout

```pinout
ic
```

| Terminal | Description |
|---|---|
| Cathode (`K`) | Banded end; connect to the positive protected line in a positive-supply shunt circuit |
| Anode (`A`) | Unbanded end; connect to the return or ground node |

The `A` suffix identifies the unidirectional version; the `CA` variant of the same series is bidirectional and has a different polarity behavior. The band marks the cathode on this unidirectional part. The pin numbers in the interactive diagram are labels for the two terminals, not physical lead numbers printed on the body.

## Typical connection

```text
Positive line ─────┬──── protected circuit
                   │
             Cathode (band)
                 [ TVS ]
                 Anode
                   │
Return / ground ───┴──── protected circuit return
```

Keep the path from the line through the TVS to the return short and low impedance so wiring and PCB inductance do not add excess voltage during a fast transient. Place suitable upstream current limiting or fusing where the source can sustain a fault; a TVS is specified to absorb pulses, not to regulate a continuous overvoltage.

## Selecting a protection level

- Normal maximum line voltage must stay below **24 V**, including tolerance and expected supply variation.
- Breakdown begins within **26.7–29.5 V** at the small 1 mA test current; this is not the peak clamp voltage.
- At **38.6 A** of the specified 10/1000 µs pulse, the TVS may reach **38.9 V**. Check the protected component's withstand level at the actual surge waveform.
- The **1500 W** rating is a peak pulse rating, not allowable steady dissipation. Derate for higher initial temperature and repeated pulses per the datasheet curves.

## Common mistakes

- **Treating the number in the part name as the clamping voltage.** This part's rated clamp is 38.9 V at 38.6 A; its normal standoff is 24 V.
- **Installing the unidirectional part backwards.** The banded cathode faces the positive line. Reversing it forward-biases the TVS during normal positive operation.
- **Using the pulse power number for a sustained fault.** A persistent overvoltage can overheat and damage a TVS even when the stated peak pulse rating is high.

## Notes

- Source: [Littelfuse SMCJ series datasheet](https://www.littelfuse.com/~/media/electronics/datasheets/tvs_diodes/littelfuse_tvs_diode_smcj_datasheet.pdf.pdf). Verify the exact orderable suffix and manufacturer before substitution; waveform and mounting assumptions can differ across suppliers.
