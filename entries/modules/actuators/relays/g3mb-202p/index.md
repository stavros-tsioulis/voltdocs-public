## Overview

The **Omron G3MB-202P** is a four-terminal, through-hole **AC-only** solid-state relay with a zero-cross turn-on circuit. It accepts a nominal 5 V DC control signal and switches a 100–240 VAC nominal load. Its input resistor and output snubber are built in. Omron marks the G3MB family as **discontinued**; identify the exact relay fitted to an existing module before using these ratings.

## Quick reference

| Parameter | G3MB-202P value |
|---|---:|
| Control input | 4–6 V DC operating range; 5 V nominal |
| Load voltage | 75–264 V AC, 50/60 Hz operating range |
| Load current | 0.10–2 A at 25 °C, derate with heat |
| Output on-state drop | 1.6 V RMS maximum |
| Off-state leakage | 1.5 mA at 200 V AC |
| One-cycle surge | 30 A peak, non-repetitive |
| Input-output dielectric test | 2500 V AC for one minute |

The 2 A load-current limit falls with ambient temperature, reaching about 0.5 A at 80 °C in Omron's derating graph. A small load below 0.1 A may not switch reliably. The zero-cross circuit waits for an AC voltage crossing before turning on, so this part cannot switch a DC load and is not suitable for phase-angle control.

## Pinout

```pinout
ic
```

Omron numbers the terminals in its **bottom-view** drawing: pin 4 is input negative, pin 3 input positive, and pins 2 and 1 are the two AC load terminals. Check PCB orientation before routing mains traces. The input is polarized; Omron warns that reverse connection can damage it.

| Pin | Function |
|---|---|
| 4 | Input − |
| 3 | Input +, nominal 5 V DC |
| 2, 1 | Series AC load switch |

## Wiring and load selection

```text
5 V control + ── pin 3         pin 4 ── control return
AC line ── pin 2  G3MB-202P  pin 1 ── AC load ── AC neutral
```

The AC load terminals go **in series** with the load. An off-state output is not a galvanic disconnect: leakage through the SSR and snubber may leave a high-impedance load partly energized. The relay dissipates heat while on; allow ventilation and follow the current derating curve. Protect inductive loads against overvoltage as directed by Omron.

> [!WARNING]
> The load circuit can carry hazardous mains voltage. Use an appropriate enclosure, PCB clearances, conductor sizing and upstream protection. Never connect a DC load to the G3MB-202P output. Module boards using a similar relay may have their own input circuit and terminal labels; verify the installed board separately.

## Sources

- [Omron G3MB datasheet](https://www.electronicaembajadores.com/Datos/pdf1/rl/rl31/g3mb_0609-298620.pdf)
- [Omron product discontinuation list](https://components.omron.com/us-en/technical-support/product-discontinuation)
