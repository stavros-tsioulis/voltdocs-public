## Overview

The **74HC125** (such as the `SN74HC125N` or `74HC125D`) is a high-speed silicon-gate CMOS logic device containing four independent non-inverting buffer / line drivers with 3-state outputs in a 14-pin DIP or SOIC package. Each of the four buffer gates is controlled by its own dedicated active-LOW output enable pin ($\overline{\text{OE}}$ or `nOE`).

When an enable pin is driven Low, the corresponding gate acts as a transparent non-inverting buffer ($Y = A$). When the enable pin is driven High, the output is forced into a high-impedance (Hi-Z) state, effectively disconnecting the gate from the output line. This capability makes the 74HC125 an essential component for driving shared bus architectures, multiplexing lines, and preventing bus contention.

The independently controlled high-impedance outputs are useful for isolating shared signal lines, including an SPI MISO line when the selected peripheral must release the bus. A 74HC125 powered at 3.3 V is suitable only for inputs that stay within its specified input-voltage range; it is **not** a direct 5 V-to-3.3 V level shifter. TI specifies normal input voltage from 0 V to VCC for SN74HC125.

## Quick reference

| Parameter | Value | Notes |
|---|---|---|
| **Logic Family** | High-Speed CMOS (74HC) | 74HCT version available for TTL thresholds |
| **Supply Voltage Range ($V_{CC}$)** | $2.0\text{ V}$ to $6.0\text{ V}$ DC | $4.5\text{ V}$ to $5.5\text{ V}$ for 74HCT |
| **Number of Channels** | 4 independent buffer gates | Individual active-LOW enables |
| **Propagation Delay ($t_{pd}$)** | $11\text{ ns}$ typical at $4.5\text{ V}$ | High-speed data throughput ($> 40\text{ MHz}$) |
| **Output Drive Current ($I_{OUT}$)** | $\pm 6.0\text{ mA}$ at $4.5\text{ V}$ | Drives up to 15 LSTTL loads |
| **3-State Leakage Current ($I_{OZ}$)** | $\pm 0.5\ \mu\text{A}$ maximum | Negligible load when in Hi-Z state |
| **Input Capacitance** | $3\text{ pF}$ typical | Minimal bus loading |
| **Package** | 14-pin DIP / SOIC-14 / TSSOP-14 | Standard logic pinout |

## Terminals

```
            +---+--+---+
     1nOE -| 1   14 |-- VCC
       1A -| 2   13 |-- 4nOE
       1Y -| 3   12 |-- 4A
     2nOE -| 4   11 |-- 4Y
       2A -| 5   10 |-- 3nOE
       2Y -| 6    9 |-- 3A
      GND -| 7    8 |-- 3Y
            +----------+
```

| Pin | Name | Type | Description |
|---|---|---|---|
| 1 | `1nOE` ($\overline{1\text{OE}}$) | Digital Input | Gate 1 Active-LOW Output Enable. Low = Enable, High = Hi-Z. |
| 2 | `1A` | Digital Input | Gate 1 Data Input. |
| 3 | `1Y` | Digital Output | Gate 1 3-State Output. |
| 4 | `2nOE` ($\overline{2\text{OE}}$) | Digital Input | Gate 2 Active-LOW Output Enable. |
| 5 | `2A` | Digital Input | Gate 2 Data Input. |
| 6 | `2Y` | Digital Output | Gate 2 3-State Output. |
| 7 | `GND` | Ground | Circuit ground reference ($0\text{ V}$). |
| 8 | `3Y` | Digital Output | Gate 3 3-State Output. |
| 9 | `3A` | Digital Input | Gate 3 Data Input. |
| 10 | `3nOE` ($\overline{3\text{OE}}$) | Digital Input | Gate 3 Active-LOW Output Enable. |
| 11 | `4Y` | Digital Output | Gate 4 3-State Output. |
| 12 | `4A` | Digital Input | Gate 4 Data Input. |
| 13 | `4nOE` ($\overline{4\text{OE}}$) | Digital Input | Gate 4 Active-LOW Output Enable. |
| 14 | `VCC` | Power | Positive DC supply rail ($+2.0\text{ V}$ to $+6.0\text{ V}$ DC). |

## The technical core

### Function truth table (each gate)

| Output Enable ($\overline{\text{OE}}$) | Data Input ($A$) | Output ($Y$) | State |
|---|---|---|---|
| **Low ($L$)** | Low ($L$) | **Low ($L$)** | Active driving (Logic 0) |
| **Low ($L$)** | High ($H$) | **High ($H$)** | Active driving (Logic 1) |
| **High ($H$)** | $X$ (Don't Care) | **High-Z ($Z$)** | Disconnected (Floating) |

### Electrical specifications (74HC125 at $25^\circ\text{C}$)

| Parameter | Symbol | Min | Typ | Max | Unit | Conditions |
|---|---|---|---|---|---|---|
| Supply Voltage | $V_{CC}$ | 2.0 | 5.0 | 6.0 | V | Operating range |
| High-Level Input Voltage | $V_{IH}$ | 3.15 | — | — | V | $V_{CC} = 4.5\text{ V}$ |
| Low-Level Input Voltage | $V_{IL}$ | — | — | 1.35 | V | $V_{CC} = 4.5\text{ V}$ |
| High-Level Output Voltage | $V_{OH}$ | 4.4 | 4.49 | — | V | $V_{CC} = 4.5\text{ V}$, $I_{OH} = -20\ \mu\text{A}$ |
| High-Level Output Voltage | $V_{OH}$ | 3.84 | 4.2 | — | V | $V_{CC} = 4.5\text{ V}$, $I_{OH} = -6.0\text{ mA}$ |
| Low-Level Output Voltage | $V_{OL}$ | — | 0.01 | 0.1 | V | $V_{CC} = 4.5\text{ V}$, $I_{OL} = 20\ \mu\text{A}$ |
| Low-Level Output Voltage | $V_{OL}$ | — | 0.17 | 0.33 | V | $V_{CC} = 4.5\text{ V}$, $I_{OL} = 6.0\text{ mA}$ |
| Propagation Delay ($A \to Y$) | $t_{pd}$ | — | 11 | 18 | ns | $V_{CC} = 4.5\text{ V}$, $C_L = 50\text{ pF}$ |
| 3-State Output Enable Time | $t_{en}$ | — | 14 | 25 | ns | $V_{CC} = 4.5\text{ V}$, $C_L = 50\text{ pF}$ |
| 3-State Output Disable Time | $t_{dis}$ | — | 14 | 25 | ns | $V_{CC} = 4.5\text{ V}$, $C_L = 50\text{ pF}$ |
| 3-State Leakage Current | $I_{OZ}$ | — | — | $\pm 0.5$ | µA | $V_{OUT} = V_{CC}$ or $GND$ |

## Usage

### Isolating a 3.3 V SPI MISO line

For a 3.3 V host and a 3.3 V peripheral, power the 74HC125 at 3.3 V. Connect the peripheral MISO signal to one `A` input, its matching `Y` output to the shared host MISO line, and that channel’s active-low `OE` to a 3.3 V chip-select signal that is low only while the peripheral is selected. The output then follows the peripheral when selected and becomes high impedance when deselected. Verify the selected device’s MISO timing and chip-select behavior.

For a 5 V host, use a level-translation design whose inputs and outputs are rated for the two voltage domains. Do not apply 5 V directly to a 74HC125 input while its VCC is 3.3 V.

## Common mistakes

- **Leaving unused inputs floating:** CMOS inputs must never float. Leaving unused gate inputs (e.g. `4A`, `4nOE`) un-connected causes parasitic oscillation, elevating quiescent current by hundreds of microamps. Tie unused inputs to $V_{CC}$ or $GND$.
- **Confusing 74HC125 with 74HC126:** The 74HC125 has **active-LOW** output enables ($\overline{\text{OE}}$: 0 = on, 1 = off). The 74HC126 has **active-HIGH** output enables (`OE`: 1 = on, 0 = off). Swapping them will completely invert bus enable logic.
- **Overdriving inputs above $V_{CC}$ on standard 74HC:** The standard 74HC series contains internal ESD clamp diodes from input pins to $V_{CC}$. When VCC is 3.3 V, do not drive a standard SN74HC125 input directly from a 5 V logic output; select a translator with verified 5 V input tolerance instead.

## Notes

- **74HC125 vs 74HC244:** The 74HC125 provides four independently enabled 1-bit gates. For wider 8-bit parallel buses or byte-wide data lines, the 20-pin **74HC244** or **74HC541** is more space-efficient, grouping eight gates under two quad-enable signals.
