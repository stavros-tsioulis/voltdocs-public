## Overview

**TDK MPZ1608S101ATAH0** is a **0603 power-line chip ferrite bead**. The imported name `MPZ1608S101A` identifies its electrical family; TDK's current catalog gives the full order code with packaging and internal suffix. A bead is placed in series with a supply path to attenuate high-frequency noise while presenting a much lower resistance to DC. Its two terminals are nonpolarized.

## Quick reference

| Parameter | Value | Condition |
|---|---:|---|
| Impedance | 100 Ω ±25% | At 100 MHz |
| Maximum DC resistance | 0.030 Ω | Manufacturer table |
| Rated current | 3.0 A | Manufacturer table; check temperature derating |
| Body | 1.6 × 0.8 × 0.6 mm nominal | 0603 / 1608 metric |
| Operating temperature | −55 to +125 °C | Catalog range |

## Application guidance

Place the bead **in series** with the rail and put local bypass capacitors near the load as the filter design requires. The **100 Ω figure applies at 100 MHz**; it is not a DC resistance or a guarantee across all frequencies. Check TDK's impedance-versus-frequency curves against the actual noise spectrum and ensure any supply resonance or transient drop is acceptable. At 3 A, even the 30 mΩ maximum DCR can produce a measurable DC drop and heating.

Size the trace and pads for the current, use TDK's recommended land pattern, and evaluate temperature derating for the installation. The bead is an EMI component and does not provide overcurrent protection. Do not substitute a 100 Ω signal-line bead merely because its impedance label matches; current and DCR may differ substantially.

## Source

- [TDK MPZ1608 power-line bead catalog](https://product.tdk.com/en/system/files?file=dam%2Fdoc%2Fproduct%2Femc%2Femc%2Fbeads%2Fcatalog%2Fbeads_commercial_power_mpz1608_en.pdf), `MPZ1608S101ATAH0` row, package, application, and frequency curves.
