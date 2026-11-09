## Overview

The STMicroelectronics BTA16-600B is a 16 A, 600 V standard triac in an insulated TO-220AB package. A gate pulse turns on conduction between A1 and A2; conduction continues until load current falls below the holding current, normally near an AC zero crossing.

## Quick reference

| Parameter | Rating |
|---|---|
| Repetitive off-state voltage | 600 V maximum |
| RMS on-state current | 16 A maximum at case temperature 86 °C |
| Gate trigger current | 50 mA maximum in quadrants I–III; 100 mA in quadrant IV |
| Package | Insulated TO-220AB |

## Terminals

With the marking facing you and leads pointing down:

| Pin | Terminal | Function |
|---|---|---|
| 1 | A1 / MT1 | Main terminal 1; gate drive is referenced to this terminal. |
| 2 | A2 / MT2 | Main terminal 2. |
| 3 | G | Gate input. |

## Key parameters

| Parameter | Maximum | Conditions |
|---|---:|---|
| Non-repetitive surge current | 160 A | One 20 ms half-cycle, initial junction 25 °C |
| Gate trigger voltage | 1.3 V | Junction 25 °C |
| Holding current | 50 mA | Junction 25 °C |

The 16 A rating depends on case temperature and thermal design. Check heatsinking, gate-drive margin, load surge and commutation for the actual application.

## Typical connection

Place A1–A2 in series with the AC load. An optotriac can provide isolated gate drive, with its resistor network referenced to A1 and sized from both datasheets. Choose zero-cross or random-phase drive for the intended behavior. Inductive loads may require an application-specific snubber.

## Selection and common mistakes

- **B** is the standard 50 mA sensitivity version; **BW** is a different Snubberless version.
- **BTA16** has an insulated tab; **BTB16** does not.
- A gate pulse cannot turn off an already conducting triac. Current must fall below the holding current.
- Do not treat the 16 A maximum as an unheatsinked continuous-current rating.

## Source

- [STMicroelectronics BTA16 datasheet](https://www.st.com/resource/en/datasheet/bta16.pdf)
