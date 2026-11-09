## Overview

The onsemi MOC3041M couples an infrared LED to a bilateral triac-driver output with a zero-cross circuit. It waits until the voltage across the output is near zero before triggering a separate power triac. It suits AC on/off switching where reduced switching noise is useful; it is **not a direct load switch**.

## Quick reference

| Parameter | Rating |
|---|---|
| Output behavior | zero-cross triac driver |
| Off-state output voltage | 400 V peak maximum |
| LED trigger current | 15 mA maximum at 25 °C |
| Continuous LED current | 60 mA absolute maximum |
| Input-to-output isolation test | 4,170 V AC RMS for 1 minute |
| Package | 6-pin DIP; lead-form options exist |

## Pin configuration

| Pin | Name | Function |
|---|---|---|
| 1 | LED anode | Positive input to the infrared LED. |
| 2 | LED cathode | Return for the input LED. |
| 3 | NC | No internal connection. |
| 4 | MT | One triac-driver output terminal. |
| 5 | NC / substrate | **Do not connect**; tied to the triac substrate. |
| 6 | MT | Other triac-driver output terminal. |

## Functional description

The zero-cross circuit inhibits off-state triggering when the main-terminal voltage is above its window. The datasheet specifies a 20 V maximum inhibit-voltage parameter. This behavior prevents arbitrary phase-angle firing. Once the external power triac conducts, it remains on until its load current falls below its holding current.

## Electrical characteristics

| Parameter | Value | Conditions |
|---|---:|---|
| Input LED forward voltage | 1.50 V maximum | 30 mA LED current, 25 °C |
| LED trigger current | 15 mA maximum | 3 V across output terminals, 25 °C |
| Static off-state dV/dt | 1,000 V/µs minimum | LED off |
| Output on-state voltage | 3.0 V maximum | 100 mA peak test current |

The 4,170 V isolation value is a one-minute dielectric test rating, not a continuous working-voltage rating. Verify the chosen package, board clearances and system insulation requirements.

## Typical application

Drive the input LED through a current-limiting resistor sized for the control voltage and at least the specified trigger current. Connect pins 4 and 6 through the manufacturer's gate-resistor network to a power triac. Check output blocking voltage, line transients, gate current, thermal behavior and isolation layout for the complete circuit.

## Common mistakes

- Using it for phase-angle dimming; its zero-cross circuit delays the trigger request until near a voltage zero crossing.
- Driving the load directly from pins 4 and 6; use an appropriately rated power triac.
- Connecting pin 5; the datasheet explicitly says to leave it unconnected.
- Treating the 400 V peak output rating as a 400 V RMS mains rating.

## Source

- [onsemi MOC3041M family datasheet](https://www.onsemi.com/download/data-sheet/pdf/moc3043m-d.pdf)
