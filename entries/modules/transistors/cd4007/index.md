## Overview

The **CD4007** (CD4007UB / CD4007UBE) is a versatile CMOS transistor array IC manufactured by Texas Instruments and onsemi. Housed in a standard 14-pin through-hole **DIP-14** package, it consists of **three P-channel and three N-channel enhancement-mode MOSFETs** on a single monolithic substrate with unbuffered, directly accessible gate, drain, and source terminals.

Operating across an ultra-wide supply voltage range of **$3.0\text{V}$ to $18.0\text{V}$ DC** with extremely high input impedance ($10^{12}\ \Omega$), the CD4007UB is one of the most famous educational and experimental ICs in electrical engineering. Because the internal transistors can be interconnected flexibly by external jumper wires, it serves as a Swiss-army-knife component for building **custom analog operational amplifiers, crystal oscillators, analog transmission gates, current mirrors, differential amplifiers, Schmitt triggers, and unbuffered CMOS inverters**.

## Quick reference

| | |
|---|---|
| **Device Type** | Dual Complementary Transistor Pair Plus Inverter |
| **Internal MOSFETs** | 3 P-Channel MOSFETs + 3 N-Channel MOSFETs |
| **Package** | 14-pin DIP (DIP-14 / PDIP-14) / 14-pin SOIC |
| **Supply Voltage Range ($V_{DD} - V_{SS}$)** | $3.0\text{ V}$ to $18.0\text{ V}$ DC ($20\text{ V}$ absolute max) |
| **Input Impedance** | $10^{12}\ \Omega$ ($1\text{ T}\Omega$) typical |
| **Gate-to-Source Threshold ($V_{GS(th)}$)**| $\approx 1.5\text{ V}$ (NMOS) / $\approx -1.5\text{ V}$ (PMOS) |
| **Output Drive Current** | $\sim 1.0\text{ mA} \dots 10\text{ mA}$ (dependent on $V_{DD}$) |
| **Propagation Delay ($t_{pd}$)** | $20\text{ ns}$ typ at $10\text{V}$ / $35\text{ ns}$ typ at $5\text{V}$ |

## Internal transistor connections and pinout (DIP-14)

The package exposes three complementary P-channel/N-channel pairs. The pairs are labelled Q1, Q2, and Q3 in the TI terminal diagram. Gates within each pair share one pin. The P-channel substrates connect to `VDD` (pin 14), and the N-channel substrates connect to `VSS` (pin 7).

```
          ┌───────────────┐
 Q2 P D ──│ 1          14 │── VDD / Q1 P D
 Q2 P S ──│ 2          13 │── Q1 P S
 Q2 G   ──│ 3          12 │── Q3 N D / Q3 P S
 Q2 N S ──│ 4          11 │── Q3 P D
 Q2 N D ──│ 5          10 │── Q3 G
 Q1 G   ──│ 6           9 │── Q3 N S
 VSS    ──│ 7           8 │── Q1 N D
          └───────────────┘
```

| Pin | Terminal | Connection |
|---|---|---|
| 1 | `Q2 P D` | Drain of Q2 P-channel MOSFET |
| 2 | `Q2 P S` | Source of Q2 P-channel MOSFET |
| 3 | `Q2 G` | Common gate of Q2 P-channel and N-channel MOSFETs |
| 4 | `Q2 N S` | Source of Q2 N-channel MOSFET |
| 5 | `Q2 N D` | Drain of Q2 N-channel MOSFET |
| 6 | `Q1 G` | Common gate of Q1 P-channel and N-channel MOSFETs |
| 7 | `VSS` | Negative supply and N-channel substrate; also Q1 N-channel source |
| 8 | `Q1 N D` | Drain of Q1 N-channel MOSFET |
| 9 | `Q3 N S` | Source of Q3 N-channel MOSFET |
| 10 | `Q3 G` | Common gate of Q3 P-channel and N-channel MOSFETs |
| 11 | `Q3 P D` | Drain of Q3 P-channel MOSFET |
| 12 | `Q3 N D / Q3 P S` | Shared Q3 N-channel drain and P-channel source terminal |
| 13 | `Q1 P S` | Source of Q1 P-channel MOSFET |
| 14 | `VDD` | Positive supply and P-channel substrate; also Q1 P-channel drain |

## Common mistakes

- **Leaving Pin 14 ($V_{DD}$) or Pin 7 ($V_{SS}$) disconnected:** Pin 14 and Pin 7 serve as the bulk substrate bias connections for all internal PMOS and NMOS wells. If they are not connected to the absolute highest and lowest DC voltages in the circuit, substrate parasitic PN diodes will forward bias and cause chip latchup.
- **Unused gate pins left floating:** As high-impedance CMOS inputs ($10^{12}\ \Omega$), floating gates pick up static charge and cause excessive shoot-through current dissipation between $V_{DD}$ and $V_{SS}$. Tie unused gate pins (pins 3, 6, 10) to $V_{SS}$ (Ground) or $V_{DD}$.

## Notes

- **"UB" Suffix:** Denotes **Unbuffered** single-stage CMOS topology, providing linear analog characteristics ideal for amplifiers, active filters, and oscillators compared to buffered (B-series) digital gates.
