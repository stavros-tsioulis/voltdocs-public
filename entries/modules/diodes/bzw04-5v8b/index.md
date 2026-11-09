## Overview

The **BZW04-5V8B** is an STMicroelectronics **bidirectional** TVS in an axial DO-15 package. It shunts surge current across a line and its reference in either direction. The **B suffix** distinguishes it from the unidirectional BZW04-5V8. ST lists this exact part as **obsolete**, so check availability when designing a new product.

## Quick reference

| Parameter | Rating | Conditions |
|---|---:|---|
| Reverse standoff voltage, $V_{RM}$ | 5.8 V | Both directions |
| Minimum breakdown voltage, $V_{BR}$ | 6.45 V | 10 mA, 25 °C |
| Maximum clamping voltage, $V_{CL}$ | 10.5 V | 38 A, 10/1000 µs pulse |
| Maximum clamping voltage, $V_{CL}$ | 13.4 V | 174 A, 8/20 µs pulse |
| Peak pulse power | 400 W | 10/1000 µs pulse; initial junction at ambient |
| Maximum leakage at standoff | 1000 µA | 5.8 V, 25 °C |
| Typical capacitance | 3500 pF | Manufacturer electrical table |

## Terminals and connection

```pinout
ic
```

The axial leads are **interchangeable electrically** for the bidirectional version. Connect one to the exposed line and the other to the return or another reference that can carry the surge current. Keep the TVS near the entry point and make the return path short. The pinout IDs identify the two leads, not anode and cathode roles.

```text
Exposed line ───────────── protected load
             │
         BZW04-5V8B
             │
           return
```

The **5.8 V** number is the standoff voltage. The clamp rises to the specified values only at their stated pulse currents and waveforms. Its **3500 pF typical capacitance** is substantial for a signal line, so verify timing and bandwidth before using it on data or analog inputs.

## Common mistakes

- **Using an A/K band rule.** The B suffix denotes the bidirectional version, whose two leads are electrically interchangeable.
- **Calling it a 5.8 V clamp.** Its breakdown starts above the standoff voltage, and clamping increases with pulse current.
- **Treating 400 W as a continuous rating.** The rating applies to a 10/1000 µs transient.

## Sources

- [STMicroelectronics BZW04 series datasheet](https://www.st.com/resource/en/datasheet/bzw04.pdf); BZW04-5V8/B electrical row.
- [STMicroelectronics BZW04-5V8B product page](https://www.st.com/en/protections-and-emi-filters/bzw04-5v8b.html) for product status.
