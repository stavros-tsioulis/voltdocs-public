## Overview

The SPT08 name here refers to SPL's **PT08-Z185R** external-drive piezoelectric sounder, sold as a PT08/SPT08 piezo speaker. It has a roughly 24 mm round sounder body and two attached lead wires. It is a capacitive piezo transducer, not an 8 Ω moving-coil loudspeaker, and it contains no oscillator. Connecting a battery across the leads will not make a sustained tone.

## Quick reference

| Parameter | Value |
|---|---|
| Drive | Alternating waveform or tone from an oscillator/driver |
| Capacitance | 0.014 µF (14 nF), per PT08-Z185R listing |
| Maximum drive | 30 V peak-to-peak across the leads |
| Reference sound output | PT08-Z185 family sheet: at least 85 dBA at 30 cm, 4 kHz, 12 Vpp square wave |
| Operating temperature | −20 °C to +60 °C |
| Size | 24 mm diameter, about 5.5 mm thick; mounting tabs bring overall length to about 34 mm |
| Leads | Red and black wires; manufacturer drawing shows approximately 85 mm lead length |

## Connection and drive

Apply an alternating waveform **between the two leads**. A few-kilohertz tone, especially near the 4 kHz test point, produces an audible alert. A microcontroller may generate the waveform with a timer or PWM output, but use a suitable driver stage when the desired voltage, capacitive current, or output exceeds the GPIO limits. A bridge driver can increase peak-to-peak voltage without applying DC across the transducer; keep the actual differential voltage below 30 Vpp.

The red and black leads identify connection polarity for consistent phase in a multi-sounder setup. The sounder is primarily capacitive, so do not use an 8 Ω amplifier load calculation or treat the leads as speaker + and speaker ground by default. Follow the chosen driver circuit's polarity and voltage limits.

## Identification and mounting

The SPT08/PT08-Z185 family is a leaded, externally excited piezo unit. The earlier draft's claim that it is a tiny surface-mount dynamic speaker was incorrect; the cited dynamic-speaker substitutes are separate products with different drive requirements. Mount using the tabs, leaving the acoustic opening clear.

## Sources

- [Akizuki PT08-Z185R listing](https://akizukidenshi.com/catalog/g/g101251), manufacturer, external-drive description, capacitance, 30 Vpp limit, temperature, and dimensions.
- [Akizuki sound-box technical appendix](https://akizukidenshi.com/goodsaffix/R8CSOUNDBOX.pdf), included SPT08/PT08-Z185 family drawing and reference sound-pressure test conditions.
