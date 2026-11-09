## Overview

Grove is Seeed Studio’s four-wire module interface. A Grove cable carries two signal positions plus VCC and ground. The connector’s shape alone does not define whether those signals are digital, analog, UART, or I²C, and the module documentation determines whether VCC is 3.3 V or 5 V. “JST-PH-like” describes its appearance and pitch class, not guaranteed mating compatibility with arbitrary PH parts.

## Grove cable positions

Seeed’s standard cable convention is yellow, white, red, black in pin order:

| Position | Typical wire | Role |
|---|---|---|
| 1 | Yellow | First signal; e.g. D0, A0, UART RX at base unit, or I²C SCL |
| 2 | White | Second signal; e.g. D1, A1, UART TX at base unit, or I²C SDA |
| 3 | Red | VCC; check the specific module’s allowed voltage |
| 4 | Black | Ground |

For UART, Seeed names RX and TX from the base unit’s point of view. The two signal lines are not a universal pair of outputs. Some modules use only one signal position.

## Connecting a module

Match the module type to a compatible port on the base board. Check the base board’s voltage and the module’s electrical limits before plugging it in. When making a custom cable, follow the connector drawing and verify all four positions from the mating face; cable colors help identification but should be checked with continuity. Read the module’s pinout for the actual signal behavior.

## Common mistakes

- Assuming every Grove port provides the same voltage or signal protocol.
- Treating the two signal positions as fixed inputs or fixed outputs.
- Assuming every 2.0 mm four-position connector mates reliably with Grove hardware.

## Sources

- [Seeed Grove system guide](https://wiki.seeedstudio.com/Grove_System/)
- [Seeed Grove cable guide](https://wiki.seeedstudio.com/How_To_Choose_The_Right_Cable/)
