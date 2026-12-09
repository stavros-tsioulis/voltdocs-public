## Overview

The **Mini360** (also sold as **Mini-360**) is a small DC-DC converter board for
powering a load at a lower voltage than its DC supply. An onboard trim
potentiometer sets the output voltage. The common MP2307DN version is a
synchronous buck converter with a shared input and output ground.

## Quick reference

| | |
|---|---|
| **Function** | Adjustable, non-isolated DC step-down |
| **Controller** | MP2307DN on common versions |
| **Input range for the MP2307 controller** | 4.75–23 V DC. Follow the limits of the actual board. |
| **Output adjustment** | Onboard trim potentiometer. Allow headroom below the input voltage. |
| **Continuous output current** | Depends on the board, input and output voltages, and cooling. Verify under load. |

## Terminals

Identify the pads by the markings on your board. Pad position and label spelling
can vary between versions.

| Marking | Type | Function |
|---|---|---|
| `IN+` | Power input | Positive terminal of the DC supply |
| `IN−` | Ground | DC supply return |
| `OUT+` | Power output | Regulated positive output to the load |
| `OUT−` | Ground | Load return. Common with `IN−`. |

## Specifications

For the common MP2307DN version, the controller has a nominal switching
frequency of 340 kHz and a nominal feedback reference of 0.925 V. The board's
feedback network and trim potentiometer set the available output range.

MPS rates the MP2307 controller for 3 A output. The Mini360 board's inductor,
PCB, and cooling determine its usable continuous current. Check the supplier's
rating for the specific board and verify the output voltage and temperature at
the intended load and ambient temperature.

## Wiring and adjustment

1. Leave the load disconnected. With the supply off, connect DC positive to
   `IN+` and supply return to `IN−`.
2. Turn on the supply and measure across `OUT+` and `OUT−` with a multimeter.
   Turn the trim potentiometer slowly until the meter reads the required voltage.
3. Switch off the supply, connect the load with the correct polarity, then
   switch on and check the voltage and temperature under load.

## Common mistakes

- **Connecting a load before setting the voltage.** Measure and set the output
  first, especially when powering 3.3 V or 5 V electronics.
- **Using a supply too close to the desired output.** A buck converter needs
  input voltage headroom to maintain regulation as the load changes.
- **Sizing the load from the controller's current rating.** Check the voltage
  at peak load and let the board reach thermal equilibrium during testing.

## Further reading

See the MP2307 component reference and the MPS controller datasheet for chip
pin functions, electrical characteristics, and the reference circuit.
