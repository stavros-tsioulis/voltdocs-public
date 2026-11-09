## Overview

The **1206L050YR** is Littelfuse's 1206 surface-mount polymer positive-temperature-coefficient (PPTC) overcurrent protector. At 23 °C it holds 0.50 A and trips at 1.00 A. The **YR** suffix is a tape-and-reel packaging code; it does not change this device into a higher-voltage 1206L050/15 or /24 variant.

## Quick reference

| Parameter | Value |
|---|---|
| Hold current, 23 °C | 0.50 A |
| Trip current, 23 °C | 1.00 A |
| Maximum operating voltage | **6 V DC** |
| Maximum fault current | 100 A under specified test conditions |
| Maximum time to trip | 0.10 s at 8.00 A |
| Initial resistance | 0.150 Ω minimum; 0.700 Ω maximum one hour after trip |
| Typical tripped dissipation | 0.6 W |
| Form | 1206 surface-mount, nonpolarized two-terminal part |

## How it works

Place the PPTC **in series** with the supply path to the load. In normal operation it has finite resistance and dissipates power. Excess current heats its polymer element and raises resistance sharply, limiting current. It remains in a high-resistance state while fault power is present; remove the fault and let it cool before expecting recovery.

**Hold current** is not a guaranteed trip threshold. At currents between hold and trip, behavior depends on ambient temperature and heat flow into the PCB. The Littelfuse table derates hold current from 0.50 A at 23 °C to about 0.25 A at 85 °C. Use the temperature curve and trip-time plot for the application.

## Selection and layout

The **6 V DC** rating is critical. The 1206L050/15 and /24 family members have the same nominal 0.5 A hold current but different maximum voltages and resistance specifications; they are separate parts. Match the PCB pads to Littelfuse's recommended land pattern and avoid nearby heat sources that alter trip behavior. A resettable PTC is a current limiter, not a guaranteed disconnect or a substitute for a fuse where fault isolation is required.

## Source

- [Littelfuse 1206L series datasheet](https://www.littelfuse.com/assetdocs/littelfuse-ptc-1206l-datasheet?assetguid=2b6a1515-d4ee-4c83-8bd4-152b4901b8f5), 1206L050 electrical row, temperature rerating, land pattern, and YR ordering code.
