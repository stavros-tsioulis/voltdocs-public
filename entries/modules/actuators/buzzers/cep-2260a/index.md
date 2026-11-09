# CEP-2260A panel-mount piezo indicator

## Overview

The CEP-2260A is a Same Sky (formerly CUI Devices) piezoelectric alarm **indicator** with a built-in drive circuit. Apply DC power to its red and black wires to produce an approximately 3.5 kHz tone. The housing has two mounting tabs for a panel or chassis. Unlike a passive piezo transducer, it does not need a separate tone generator.

## Quick reference

| Parameter | Value |
|---|---|
| Rated input | 12 V DC |
| Operating input | 3–20 V DC |
| Current consumption | 10 mA maximum at 12 V |
| Rated tone frequency | 3.5 kHz typical (3–4 kHz range) |
| Sound pressure | 93 dB minimum at 30 cm and rated voltage |
| Body | Ø32 × 13.5 mm; mounting tabs extend beyond body |
| Weight | 7.7 g typical |
| Operating temperature | −30 to +85 °C |

The 93 dB figure is measured **30 cm** from the indicator at its rated voltage. It is not directly comparable with buzzer ratings measured at 10 cm.

## Wire leads and connection

The datasheet's mechanical drawing identifies a **red** and a **black** lead. Connect red to positive DC and black to the supply return. A low-side transistor can switch the black lead for on/off control when the controlling logic pin cannot supply the buzzer current or does not share its supply voltage.

```text
+12 V DC ── red [ CEP-2260A ] black ── switch / transistor ── ground
```

Do not connect the 12 V lead directly to a low-voltage microcontroller pin. For logic control, use a driver rated for the supply and load, with a common ground when appropriate. The internal oscillator sets the tone; external PWM is only needed if the application intentionally pulses the audible alarm on and off.

## Mounting

The body is 32 mm in diameter, while the tab-to-tab extent is 44 mm in the mechanical drawing. The drawing shows two mounting holes and approximately 140 mm wire leads. Confirm hole spacing and panel clearance from the drawing when designing the enclosure. The device has no stated IP rating and is not specified as washable.

## Sources

- [Same Sky CEP-2260A datasheet and mechanical drawing](https://www.sameskydevices.com/product/resource/cep-2260a.pdf)
- [Same Sky product page](https://www.sameskydevices.com/product/audio/buzzers/audio-indicators/cep-2260a)
