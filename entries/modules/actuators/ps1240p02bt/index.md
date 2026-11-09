# PS1240P02BT piezoelectric buzzer

## Overview

The TDK PS1240P02BT is a two-terminal, through-hole piezoelectric sounder. It has **no internal oscillator**: an external circuit must apply an alternating waveform to make a tone. TDK specifies its sound output with a 4 kHz rectangular waveform. Use the exact part number when checking dimensions and acoustic ratings; the thinner PS1240P02CT3 is a separate part with different specifications.

## Quick reference

| Parameter | PS1240P02BT |
|---|---|
| Technology | Externally driven piezoelectric buzzer, TDK PS series |
| Rated test drive | 3 V<sub>0–p</sub> rectangular wave at 4 kHz |
| Sound pressure | At least 70 dB(A) at 10 cm under the rated test conditions |
| Maximum input | 30 V<sub>0–p</sub>, **without DC bias** |
| Operating temperature | −10 to +70 °C |
| Body size | Ø12.2 ± 0.5 mm × 6.5 ± 0.5 mm |
| Terminal pitch | 5 mm |

The 70 dB(A) figure is a minimum measured at 4 kHz and 3 V<sub>0–p</sub> rectangular drive, at 25 ± 5 °C and 60 ± 10% relative humidity. It is not a guaranteed output at every frequency or voltage.

## Terminals and drive

The two leads connect across the piezo element. TDK's catalog drawing does not assign a plus or minus function to either lead; the terminal labels in this entry identify the two connections, not electrical polarity. Apply the drive waveform **between** them. A steady DC supply will not generate a continuous tone.

```text
oscillator / driver output ── PIEZO_A  [ PS1240P02BT ]  PIEZO_B ── driver return
```

For a simple low-voltage demonstration, a timer or microcontroller output can generate an approximately 4 kHz square wave with the other lead at circuit ground, provided the output's voltage and current limits are respected. A dedicated driver or push-pull circuit may be needed for a louder tone. Keep the voltage across the buzzer within TDK's 30 V<sub>0–p</sub> maximum, with no DC bias; check the driver's own limits separately.

## Mechanical and application notes

The cylindrical body is intended for through-hole mounting with two pins on 5 mm pitch. TDK lists wave soldering for this part. Sound level depends on the drive frequency, waveform, voltage, and mounting, so tune the circuit acoustically if a particular alert sound is needed. The catalog provides frequency-versus-sound-pressure curves for sine and rectangular drive.

Do not substitute the PS1240P02CT3 specifications: that variant has a 3.5 mm body height and a different specified minimum sound pressure. Do not assume a generic “PS1240” listing identifies this exact BT version.

## Sources

- [TDK PS1240P02BT product page](https://product.tdk.com/en/search/sw_piezo/sw_piezo/piezo-buzzer/info?part_no=PS1240P02BT)
- [TDK PS series piezoelectric buzzer catalog, PS1240P02BT page](https://product.tdk.com/en/system/files/dam/doc/product/sw_piezo/sw_piezo/piezo-buzzer/catalog/piezoelectronic_buzzer_ps_en.pdf)
