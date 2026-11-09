## Overview

The **WS2811** is a Worldsemi three-channel, constant-current **RGB LED driver**. Each IC takes **24 serial data bits** for its own red, green, and blue PWM outputs, reshapes the remaining stream, and sends it through **DO** to the next IC. The pinout and figures below follow the Worldsemi **V1.2** datasheet; other revisions have differed, especially at pin 7 and in electrical limits.

## Quick reference

| Parameter | Value | Conditions |
|---|---:|---|
| Logic supply for electrical characteristics | 4.5–5.5 V | Worldsemi V1.2 test range |
| RGB sink current | 16.5 mA typ; 15.5–17.5 mA | At 5 V, specified full-on input |
| Channels and grayscale | 3 × 8-bit | 24 bits per driver |
| Serial data order | R, then G, then B | Most-significant bit first |
| Logic high at DIN | ≥0.55 × VDD | Datasheet minimum |
| Logic low at DIN | ≤0.3 × VDD | Datasheet maximum |
| Reset low interval | >280 µs | Latches frame and prepares next one |
| RGB output port withstand | 20 V | Absolute rating, not a VDD rating |

## Pin configuration

```pinout
ic
```

| Pin | Name | Purpose |
|---|---|---|
| 1 | OUTR | Red LED current sink |
| 2 | OUTG | Green LED current sink |
| 3 | OUTB | Blue LED current sink |
| 4 | GND | Logic and LED return |
| 5 | DO | Serial output to next driver |
| 6 | DIN | Serial input from controller |
| 7 | NC | Leave open for this datasheet revision |
| 8 | VDD | IC logic supply |

## Connection and data flow

```text
Controller data ── DIN [WS2811] DO ── DIN [next WS2811]
                         │ │ │
                       OUTR G B → LED cathodes
LED anodes ──────────────────────→ suitable LED supply
GND ─────────────────────────────→ shared ground
```

The outputs **sink** LED current, so connect LED anodes to their suitable positive supply and their cathodes to OUTR/OUTG/OUTB. Share ground with the controller and decouple VDD close to the IC. The datasheet shows 5 V, 12 V, and 24 V LED-supply examples with different support resistors; a **12 V or 24 V strip supply is not a direct 12 V or 24 V rating for VDD**. Follow the chosen application circuit when using a higher strip voltage.

Send data in **RGB** order for this revision. Each driver consumes its own 24 bits, passes the remainder downstream, and updates outputs when DIN stays low for more than **280 µs**. A 3.3 V controller driving a 5 V WS2811 needs its high level checked against **0.55 × VDD**; use a suitable level shifter if the margin is insufficient.

## Common mistakes

- **Tying pin 7 to VDD from an older SET-pin drawing.** This V1.2 datasheet identifies pin 7 as NC; verify the exact revision in hand.
- **Applying the LED strip voltage directly to VDD.** Use the manufacturer's supply circuit and keep the IC pin within its own limits.
- **Assuming every addressable LED uses GRB order or the same reset timing.** This datasheet specifies RGB order and a reset interval over 280 µs.

## Source

- [Worldsemi WS2811 V1.2 datasheet](https://www.tme.eu/Document/a187de0dffa8032c3974886956351151/WS2811.pdf), hosted by TME; pin functions, electrical conditions, and application circuits are scoped to that revision.
