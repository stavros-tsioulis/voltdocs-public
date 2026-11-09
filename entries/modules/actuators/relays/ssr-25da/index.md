## Overview

The Fotek **SSR-25DA** is a four-terminal, single-phase solid-state relay. A polarized DC signal controls a zero-cross semiconductor switch in series with an **AC** load. It is not an electromechanical changeover relay and it has no normally closed terminal. The **DA** suffix distinguishes this DC-input, AC-output type from the DC-output **DD** variants.

## Quick reference

| Parameter | Value |
|---|---|
| Control input | 4–32 V DC on terminal 3 (+) and terminal 4 (−), per Fotek's current product specification |
| AC load range | 24–380 V AC on terminals 1 and 2 |
| Rated load current | 25 A, subject to case temperature and heat-sink limits |
| Switching | Zero-cross turn-on, suitable for ordinary on/off control of AC loads |
| Leakage while off | Older Fotek series sheet lists 3 mA for SSR-25DA; another manufacturer product revision lists up to 5 mA |
| On-state drop | About 1.6 V at 25 °C in the older series sheet |
| Package | Four screw terminals, panel-mount base; about 60 × 45 mm mounting envelope |

Fotek documentation from different revisions gives different control thresholds and leakage figures. Use the datasheet supplied with the actual unit for a final design; this page uses the current 4–32 V product-page input range and shows the older sheet's values where noted.

## Terminal functions

| Terminal | Function |
|---|---|
| 1 | One end of the AC load switch; connect in series with the load and AC supply |
| 2 | Other end of the AC load switch |
| 3 (+) | Positive DC control input |
| 4 (−) | Negative DC control input |

The AC output pair is not a dry mechanical contact. Off-state leakage can leave a small load energized enough to glow or make a high-impedance meter read voltage. Disconnect the upstream supply before servicing a load.

## Wiring and thermal design

Wire terminals **1–2 in series** with the single-phase AC load and feed **3–4** from a compatible DC driver, observing polarity. The control input is isolated from the load circuit; it is not a source of power for the load. Check that the controller can supply the unit's specified trigger current; a Fotek product specification lists up to 12 mA.

The semiconductor dissipates heat while on. At the older sheet's approximate 1.6 V on-state drop, 25 A would correspond to roughly **40 W** of dissipation. Mount to a properly sized heat sink with suitable thermal interface and use the manufacturer's current-versus-case-temperature curve. A 25 A marking does not mean 25 A continuously without cooling. Provide an appropriately rated fuse and enclosure for the AC circuit.

Zero-cross switching delays turn-on until near an AC voltage zero crossing. The part is intended for AC loads; it will not switch a DC load off as a normal DC relay would. Do not use an SSR as the only means of safe isolation: leakage and semiconductor failure modes differ from an open mechanical contact.

## Sources

- [Fotek SSR-25DA product page](https://www.fotek.com.tw/en-gb/product/801), exact model and current product family.
- [Fotek SSR series datasheet](https://photosensor.com.tw/Catalogue/SSR%20Series.pdf), terminal numbers, older electrical limits, dimensions, and thermal derating graph.
