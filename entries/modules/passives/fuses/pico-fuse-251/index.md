## Overview

The **Littelfuse 251 PICO II** family is a **very fast-acting, subminiature axial-leaded fuse** for secondary protection in space-constrained equipment such as power supplies, displays, and lighting. Available ratings span **0.062–15 A**. The two leads are nonpolarized, and the fuse is a one-time device. A 251 axial fuse is not the same package as a Nano² surface-mount fuse.

## Quick reference

| Parameter | Value |
|---|---|
| Current range | 0.062–15 A; select an exact part number |
| Maximum voltage | 125 V for 0.062–10 A parts; 32 V for 12–15 A parts |
| Interrupting rating | 300 A at 125 V DC and 50 A at 125 V AC for 0.062–10 A; 300 A at 32 V DC and 50 A at 32 V AC for 12–15 A |
| Operating temperature | −55 to +125 °C, with temperature rerating |
| Construction | Epoxy-coated body, tin-coated copper axial leads |
| Opening behavior | At 100% rating, at least 4 h; at 200%, 1 s maximum for 0.062–7 A, 3 s for 10 A, 10 s for 12–15 A |

## Selection and installation

Choose the **exact current variant** from the datasheet, then check its voltage, interrupting rating, time-current curve, and steady-state derating. As an example, `251.500` is the 0.5 A version; the table gives a nominal 0.302 Ω cold resistance and 0.0598 A²s melting I²t. Those figures do not apply to other 251 ratings.

Solder the axial leads into the protected conductor path. The manufacturer provides wave and hand-solder parameters and says the 251 series is **not recommended for IR or convection reflow**. Use it only as secondary protection where appropriate; do not assume a small axial fuse replaces a primary branch-circuit protective device. If it opens, isolate the circuit, diagnose the fault, and install a matching new fuse.

## Source

- [Littelfuse 251 PICO II datasheet](https://www.littelfuse.com/assetdocs/fuse-251-datasheet?assetguid=f47a0bb7-8ede-4679-9646-7114c3787688), current-specific ratings, opening limits, construction, and soldering guidance.
