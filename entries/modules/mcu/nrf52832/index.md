## Overview

The **nRF52832** is a 64 MHz Cortex-M4 wireless SoC with a 2.4 GHz radio, Bluetooth Low Energy support, NFC-A tag hardware, and an eight-input SAADC. This pinout covers the **48-lead QFN** package. WLCSP variants use ball coordinates and need their own pin map.

## Quick reference

| Parameter | Value |
|---|---|
| Main supply | 1.7–3.6 V |
| CPU | Cortex-M4 with FPU, up to 64 MHz |
| Memory | Up to 512 KB flash and 64 KB RAM, depending on part variant |
| Radio | 2.4 GHz BLE, ANT, and proprietary modes |
| GPIO | P0.00–P0.31; NFC pins need configuration to act as GPIO |
| Analog inputs | AIN0–AIN7 on P0.02–P0.05 and P0.28–P0.31 |
| Debug | SWDCLK (lead 25), SWDIO (lead 26) |
| Package shown | QFN48, 6 × 6 mm, plus exposed ground pad |

## Key connections

| Leads | Signal | Design guidance |
|---|---|---|
| 13, 36, 48; 31, 45; exposed pad | VDD; VSS | Connect and decouple all supplies; ground the exposed pad. |
| 1, 32, 33, 46, 47 | DEC1–DEC4, DCC | Internal regulator nodes. Use the capacitors and optional DC/DC inductor from Nordic's reference circuit. Do not load them as external power rails. |
| 34, 35 | XC1, XC2 | 32 MHz crystal connections required for the radio clock. |
| 2, 3 | P0.00/XL1, P0.01/XL2 | GPIO or optional 32.768 kHz crystal. |
| 11, 12 | NFC1/P0.09, NFC2/P0.10 | NFC antenna terminals at reset; configure them before GPIO use. |
| 25, 26 | SWDCLK, SWDIO | Programming and debug access. |
| 30 | ANT | Single-ended RF output. Use the specified matching network and antenna layout. |
| 44 | NC | Leave unconnected. |

## Design notes

- Nordic recommends low drive and low-frequency use for P0.22–P0.31 because these leads sit near the radio and can affect RF performance.
- Check the exact orderable part for its flash/RAM capacity and package before choosing a footprint.
- Route the antenna and regulator components from the Nordic reference circuitry, including grounding and keep-out guidance.
- P0.21 can be configured as an active-low reset input; its reset function is not a dedicated always-on lead.
