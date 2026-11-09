## Overview

The **PESD3V3L1BA** is a Nexperia bidirectional ESD and surge protection diode for **one signal line**. Connect the two-terminal SOD323 device between the line and its reference, usually ground. Its maximum reverse standoff rating is **3.3 V**; a transient drives the device into conduction and shunts current away from the protected circuit.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Reverse standoff voltage, $V_{RWM}$ | 3.3 V max | 25 °C |
| Breakdown voltage, $V_{BR}$ | 5.8–6.9 V | $I_R = 5$ mA, 25 °C |
| Clamping voltage, $V_{CL}$ | 26 V max | 18 A, 8/20 µs pulse, 25 °C |
| Rated peak pulse current, $I_{PPM}$ | 18 A | Nonrepetitive 8/20 µs pulse |
| Rated peak pulse power | 500 W | Nonrepetitive 8/20 µs pulse |
| Reverse leakage, $I_{RM}$ | 0.09 µA typ; 2 µA max | 3.3 V, 25 °C |
| Diode capacitance, $C_d$ | 101 pF typ | 0 V bias, 1 MHz, 25 °C |

## Terminals and connection

```pinout
ic
```

The datasheet names pins **1** and **2** K1 and K2: cathodes of two internal opposing diodes. The complete device is **bidirectional**, so neither terminal is a single anode or cathode for the whole part. Either orientation provides bidirectional clamping.

```text
Connector signal ────────────── protected input
                 │
              PESD3V3L1BA
                 │
                GND
```

Place the diode close to the connector, with short branches to the signal and ground return. The **26 V** clamp rating applies at the stated **18 A** surge test, not during normal operation. The **101 pF typical** zero-bias capacitance can load fast or high-impedance signals; check the interface's capacitance budget.

## Common mistakes

- **Using ordinary diode polarity rules.** This is a bidirectional clamp, so A/K labels for the whole device are misleading.
- **Treating 3.3 V as its clamping voltage.** This is the maximum standoff rating; breakdown and surge clamping occur at higher voltages.
- **Placing it far from the connector.** Long signal or ground paths increase transient voltage at the protected input.

## Source

- [Nexperia PESD3V3L1BA datasheet](https://assets.nexperia.com/documents/data-sheet/PESD3V3L1BA.pdf).
