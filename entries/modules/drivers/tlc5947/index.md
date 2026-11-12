## Overview

The **TLC5947** is a 24-channel constant-current LED sink driver. Each output has a 12-bit (4096-step) grayscale PWM value, and a single resistor at `IREF` sets the full-scale current for all channels. The IC operates from **3.0–5.5 V**; LED output pins may see up to **30 V** in the recommended operating range. The pinout below is for the **TLC5947DAP 32-pin HTSSOP** package, viewed from above. The RHB VQFN variant has a different pin numbering.

## DAP HTSSOP-32 pinout

```text
                    ┌───────────────────┐
          GND     1 │                   │ 32  VCC
          BLANK   2 │                   │ 31  IREF
          SCLK    3 │                   │ 30  XLAT
          SIN     4 │     TLC5947DAP    │ 29  SOUT
          OUT0    5 │                   │ 28  OUT23
          OUT1    6 │                   │ 27  OUT22
             ...    │                   │     ...
          OUT10  15 │                   │ 18  OUT13
          OUT11  16 │                   │ 17  OUT12
                    └───────────────────┘
                  Exposed underside thermal pad
```

| Pins | Function |
|---|---|
| 1 `GND`, 32 `VCC` | Ground and 3.0–5.5 V IC supply |
| 2 `BLANK` | High forces all sinks off and resets the grayscale counter; low allows PWM output |
| 3 `SCLK`, 4 `SIN` | Serial clock and grayscale data input; input data shift on the rising clock edge |
| 5–28 `OUT0`–`OUT23` | Constant-current sink outputs for LED cathodes, in ascending channel order |
| 29 `SOUT` | Serial data output for cascading another TLC5947 |
| 30 `XLAT` | Rising edge transfers shifted data to the grayscale latches |
| 31 `IREF` | Resistor to ground sets the full-scale output current |

Connect LED anodes to a suitable LED supply and cathodes to the sink outputs. The **30 V** output rating is a limit on the voltage at each `OUTn` pin, not the IC's `VCC` supply. Each channel supports **2–30 mA** in the recommended operating range. A standalone device accepts up to **30 MHz** SCLK; TI specifies **15 MHz** for cascaded devices with a 50% clock duty cycle.

## Current setting and data transfer

The datasheet's ideal current formula is **I(OUT) = 41 × 1.20 V / R(IREF)**. For a 20 mA full-scale setting, this gives about **2.46 kΩ** from IREF to ground. Check output voltage and package dissipation at the selected current, especially when many LEDs are on simultaneously.

Shift 24 × 12 = **288 bits** of grayscale data through `SIN` using `SCLK`; pulse `XLAT` high to transfer the shifted frame. `SOUT` presents data on the falling clock edge for daisy chaining. The internal oscillator repeats the stored PWM frame without continuous serial traffic. Keep `BLANK` at a defined level so the outputs behave predictably.

Solder the exposed thermal pad to PCB copper for heat dissipation and bypass VCC near the package. Consult the [TI TLC5947 datasheet](https://www.ti.com/lit/ds/symlink/tlc5947.pdf) for the RHB pin map, exact timing, thermal limits, and application circuit.
