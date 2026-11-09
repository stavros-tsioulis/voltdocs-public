# KPEG242-5V active piezo buzzer

## Overview

The Kingstate KPEG242-5V is a two-terminal, through-hole **piezo indicator** with an internal oscillator. Supply DC power and it produces a continuous tone. A microcontroller need only switch it on and off for an alarm pattern. The specifications here apply to **KPEG242-5V**.

## Quick reference

| Parameter | Current Kingstate product listing |
|---|---|
| Rated supply | 5 V DC |
| Current consumption | 10 mA maximum at 5 V DC |
| Tone frequency | 3.8–4.8 kHz |
| Sound pressure | 83 dB minimum at 10 cm and 5 V DC |
| Tone | Continuous while powered |
| Body size | Ø13.9 × 7.5 mm |
| Operating temperature | −40 to +85 °C |

An older Kingstate approval sheet gives different values for current, sound level, temperature, and height. Those older values are **not substituted** for the current Kingstate listing. Obtain the current approval drawing for a production design if the exact footprint, environmental grade, or guaranteed limit matters.

## Terminals and wiring

The older Kingstate mechanical drawing shows a **+** mark on the housing for the positive terminal. Use that mark on the received part to orient it. Connect the other terminal to DC return, directly or through a low-side switch.

```text
+5 V ── marked + [ KPEG242-5V ] negative lead ── switch / transistor ── GND
```

Check the controller output rating before driving the buzzer directly from GPIO. A transistor is useful when switching from a lower-voltage controller or when the pin cannot comfortably supply the load current. Kingstate's current page states a 5 V rating; it does not give an operating-voltage range, so do not infer one from the older sheet for current production.

## Sources

- [Kingstate current KPEG242-5V product listing](https://www.kingstate.com.tw/product/60)
- [Older Kingstate approval drawing showing the + marking](https://ultran.ru/upload/iblock/d1d/KPEG242_5V.pdf)
