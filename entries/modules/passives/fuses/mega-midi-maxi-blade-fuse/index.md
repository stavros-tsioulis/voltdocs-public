## Overview

**MEGA, MIDI, and MAXI are three different automotive fuse formats**, not names for one interchangeable part. Littelfuse's standard 32 V DC versions are compared here. **MEGA 298** and **MIDI 498** attach with bolts; **MAXI 299** has two flat blades that plug into a MAXI holder. Each is a nonpolarized, one-time fuse. Other voltage variants exist, so verify the exact series and ordering code before design or replacement.

## Quick reference

| Family | Connection | Standard 32 V DC current range | Typical use |
|---|---|---:|---|
| MEGA 298 | Bolt-down | 40–500 A | Battery, alternator, and heavy cable protection |
| MIDI 498 | Bolt-down | 30–200 A | Compact high-current wiring protection |
| MAXI 299 | Plug-in blade | 20–80 A | Time-delay protection in a MAXI fuse block |

Littelfuse lists **2 kA interrupting at 32 V DC** for MEGA 298 and MIDI 498, and **1 kA at 32 V DC** for MAXI 299. These are family values for the cited 32 V products, not a guarantee for other voltage variants or manufacturers. MEGA and MAXI use time-delay diffusion-pill designs; consult the exact time-current curve for the selected fuse. For MAXI 299, the datasheet states opening in **60–1800 s at 135%** of rating and **2–50 s at 200%**.

## Selection and installation

Select the fuse using the circuit's normal and startup current, wire ampacity, system voltage, and available short-circuit current. Match the current rating, connection style, hole spacing or blade dimensions, holder, and interrupting capacity. The MEGA 298 product page says **300–500 A variants are for short-circuit protection only**; do not treat their ampere marking as a continuous-load promise. Littelfuse provides separate derating curves for the families.

Mount MEGA or MIDI in the corresponding covered bolt-down holder and use the hardware and torque specified for the exact fuse/holder combination. Push a MAXI fuse into a compatible MAXI holder; it is not a bolt-down part. Disconnect the supply before service, investigate a blown fuse, and replace it with the same required specification. A fuse that fits mechanically can still have the wrong voltage, speed, or breaking capacity.

## Sources

- [Littelfuse automotive fuse overview](https://www.littelfuse.com/assetdocs/mining-application-brochure?assetguid=6180be2f-9d34-4bf0-a878-c4d69b8d8c59), family styles, ranges, and applications.
- [Littelfuse MEGA 298 product page](https://www.littelfuse.com/products/fuses-overcurrent-protection/fuses/automotive-fuses/bolt-down-fuses/mega/298), MEGA interrupting and 300–500 A usage note.
- [Littelfuse MIDI 498 product page](https://www.littelfuse.com/products/fuses-overcurrent-protection/fuses/automotive-fuses/bolt-down-fuses/midi/498), MIDI 32 V variants and interrupting rating.
- [Littelfuse MAXI 299 datasheet](https://www.littelfuse.com/assetdocs/littelfuse-datasheet-299-maxi32v?assetguid=68b8bbe8-3e51-4c7b-bbda-3c71667f75f3), ratings and time-current limits.
