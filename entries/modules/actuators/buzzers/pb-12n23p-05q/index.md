# PB-12N23P-05Q self-oscillating buzzer

## Overview

The Mallory Sonalert PB-12N23P-05Q is a through-hole DC buzzer with its own oscillator. Apply a suitable DC supply and it produces a continuous tone near 2.3 kHz. It is an **indicator**, rather than a passive transducer that requires a 2.3 kHz drive waveform.

## Quick reference

| Parameter | Value |
|---|---|
| Rated supply | 5 V DC |
| Operating supply | 4–7 V DC |
| Current consumption | 30 mA maximum at 5 V |
| Oscillation frequency | 2,300 ± 400 Hz |
| Sound pressure | At least 85 dB at 10 cm, at 5 V |
| Tone | Continuous while powered |
| Operating temperature | −20 to +70 °C |
| Body | Ø12 mm; 9.0 mm nominal height, with production tolerance |
| Pin spacing | 7.6 ± 0.2 mm in the outline drawing |

Mallory issued a product-change notice for a body-height change to **9.0 mm +0.7/−0.2 mm**. Check clearance against that tolerance, especially when replacing older stock.

## Terminals and wiring

Apply positive DC to the buzzer's positive terminal and connect its negative terminal to supply return or a suitable switch. The manufacturer outline shows the two pin positions but **does not mark which physical pin is positive**. Verify the polarity marking or supplier-specific installation drawing on the part received before wiring or laying out the PCB. The pinout here names electrical functions without claiming a physical left/right assignment.

```text
+5 V ── DC+ [ PB-12N23P-05Q ] DC− ── switch / transistor ── GND
```

A microcontroller can pulse the buzzer on and off through a driver to make an alarm pattern. It does not need to generate the 2.3 kHz carrier tone. The 30 mA maximum at the rated supply may exceed a controller pin's output rating, so check that rating before direct GPIO drive. Use a transistor when the controller cannot carry the load current or runs at a different voltage.

The manufacturer's drawing gives wave- and hand-soldering conditions. Confirm the assembly process and body clearance from the current drawing.

## Sources

- [Mallory Sonalert PB-12N23P-05Q sales outline and electrical ratings](https://www.mspindy.com/spec-sheets/PB-12N23P-05Q.pdf)
- [Mallory product-change notice for the 9 mm body height](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/4846/PCN_458_PCN22004.pdf)
