## Overview

The **S-8254A** is an ABLIC protection IC for three or four lithium-ion or lithium-polymer cells in series. It monitors each cell for overcharge and overdischarge and senses discharge overcurrent. Its `COP` and `DOP` outputs control external charge and discharge FETs. Detection thresholds depend on the complete orderable suffix; select the version that matches the cells and pack requirements.

The operating supply range is 2–24 V. The `SEL` input chooses three-cell or four-cell operation.

## Pinout (16-pin TSSOP, top view)

| Pin | Signal | Function |
|---|---|---|
| 1 | `COP` | Open-drain output controlling the external charge FET. |
| 2 | `VMP` | Detects voltage between `VC1` and `VMP` for overcurrent level 3. |
| 3 | `DOP` | CMOS output controlling the external discharge FET. |
| 4 | `VINI` | Overcurrent level 1 and 2 voltage-detection input relative to `VSS`. |
| 5 | `CDT` | Capacitor for overdischarge and overcurrent level 1 delay times. |
| 6 | `CCT` | Capacitor for overcharge delay time. |
| 7 | `VSS` | Negative supply and bottom of cell 4. |
| 8, 9 | `NC` | No internal connection. |
| 10 | `SEL` | Low selects three-cell protection; high selects four-cell protection. |
| 11 | `CTL` | Overrides normal charge and discharge FET control when high or open. |
| 12 | `VC4` | Junction between cells 3 and 4. |
| 13 | `VC3` | Junction between cells 2 and 3. |
| 14 | `VC2` | Junction between cells 1 and 2. |
| 15 | `VC1` | Top of cell 1. |
| 16 | `VDD` | Positive supply and top of cell 1. |

Cell numbering in the [ABLIC datasheet](https://www.ablic.com/en/doc/datasheet/battery_protection/S8254A_E.pdf) starts at the **positive end** of the stack: cell 1 is at `VDD` / `VC1`; cell 4 is nearest `VSS`. Follow its separate three-cell or four-cell connection example when wiring the cell taps, sense inputs, and external FETs.

## Configuration and timing

- Tie `SEL` to `VSS` for three cells or `VDD` for four cells. An open `SEL` has undefined behavior.
- Drive `CTL` low for normal protection-controlled FET outputs. High or open forces `COP` high impedance and `DOP` to `VDD`.
- A capacitor on `CCT` sets overcharge detection delay. A capacitor on `CDT` sets overdischarge and first-level overcurrent delays; second- and third-level overcurrent delays are internal.
- Check the full part number's threshold table before choosing cells or MOSFETs. The S-8254A family includes multiple overcharge, overdischarge, overcurrent, and zero-volt charging options.

This IC is a protection controller, not a cell-balancing charger. The FETs, current path, and charger still need to be selected for the finished battery pack.
