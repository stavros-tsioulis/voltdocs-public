## Overview

The **Sensata-Crydom CWD2425** is a single-channel, panel-mount **AC solid-state relay**. Its 3–32 V DC input controls a normally-off, back-to-back SCR output rated for 24–280 V AC. The unsuffixed model uses **zero-voltage turn-on**; the `-10` variant has a different, instantaneous turn-on behavior. The CWD2425 is not the D2425 from another Crydom series, so use this part's own ratings and mounting instructions.

## Quick reference

| Parameter | CWD2425 value |
|---|---:|
| Control input | 3–32 V DC |
| AC load voltage | 24–280 V RMS |
| Load current range | 0.15–25 A RMS, subject to heat sinking |
| Maximum one-cycle surge | 570 A peak at 50 Hz; 600 A peak at 60 Hz |
| Maximum on-state voltage drop | 1.3 V peak at rated current |
| Maximum off-state leakage | 1 mA RMS at rated voltage |
| Input-output-base dielectric test | 4000 Vrms |

The 25 A figure is a **thermally constrained maximum**, not a current available from the bare relay in any ambient. The manufacturer specifies heat sinking and provides derating curves. Choose the heat sink, mounting interface and protective device for the actual ambient and load current; check inrush separately from continuous current.

## Screw terminals

```pinout
ic
```

| Marking | Function |
|---|---|
| `1/L1` | One AC output terminal, typically line side |
| `2/T1` | Other AC output terminal, typically load side |
| `+3/A1` | Positive DC control input |
| `4/A2` | Negative DC control return |

The AC load may be wired through either output terminal direction; the DC control input **is polarized**. The terminals are screw clamps, not IC pins. Confirm the markings on the installed unit and torque the screws to the datasheet's values.

## Wiring and thermal design

```text
DC control + ── +3/A1       4/A2 ── DC control return
AC line ─────── 1/L1  CWD2425  2/T1 ── AC load ── AC neutral
```

The standard zero-cross output turns on near an AC voltage crossing and turns off when load current falls to zero. It cannot switch DC. Off-state leakage can be enough to light an indicator or leave a high-impedance load energized. The input is current regulated; Sensata lists 10–15 mA input current for its CWD series, so verify that the controller or driver can supply it.

> [!WARNING]
> Install the SSR on a suitable heat sink and check the derating curve before loading it near 25 A. Use an enclosure, conductor size, fuse or breaker, and insulation spacing appropriate for the AC circuit. The removable touch-safe cover does not replace isolation of the whole assembly. Do not use the SSR as a safety disconnect.

## Sources

- [Sensata-Crydom CW24 series datasheet](https://www.mouser.com/datasheet/2/657/sensata_cw24_series_panel_mount_relay_datasheet-2933636.pdf)
- [Crydom CW24 terminal-marking drawing](https://www.jameco.com/Jameco/Products/ProdDS/468084.pdf)
