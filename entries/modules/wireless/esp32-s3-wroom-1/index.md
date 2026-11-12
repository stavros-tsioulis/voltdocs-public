## Overview

The **ESP32-S3-WROOM-1** is an Espressif module built around a dual-core 240 MHz Xtensa LX7 MCU with 2.4 GHz Wi-Fi and Bluetooth 5 LE. The module includes a 40 MHz crystal, on-module SPI flash, RF matching, and a PCB antenna. Flash and optional PSRAM capacity depend on the orderable variant. The pinout here is the **41-pad module**, viewed from above; a DevKitC board has different header numbering.

## Module pad map

The antenna and its keepout zone are at the top of the module. Pads 1–14 run down the left edge, 15–26 run left to right along the bottom, 27–40 run up the right edge, and pad 41 is the center exposed ground pad.

| Pads | Signals |
|---|---|
| 1, 40, 41 | `GND`; pad 41 is the center exposed ground pad |
| 2 | `3V3` supply, 3.0–3.6 V |
| 3 | `EN` chip enable; keep at a defined level |
| 4–7 | `IO4`, `IO5`, `IO6`, `IO7` |
| 8–14 | `IO15`, `IO16`, `IO17`, `IO18`, `IO8`, `IO19`, `IO20` |
| 15–26 | `IO3`, `IO46`, `IO9`, `IO10`, `IO11`, `IO12`, `IO13`, `IO14`, `IO21`, `IO47`, `IO48`, `IO45` |
| 27–35 | `IO0`, `IO35`, `IO36`, `IO37`, `IO38`, `IO39`, `IO40`, `IO41`, `IO42` |
| 36, 37 | `RXD0` (GPIO44), `TXD0` (GPIO43) |
| 38, 39 | `IO2`, `IO1` |

Most `IO` pads have software-selectable peripheral functions. Pads **13/14** are GPIO19/GPIO20 and can form the USB D−/D+ pair. Pads **27, 15, 26, and 16** expose GPIO0, GPIO3, GPIO45, and GPIO46 respectively; these have boot-strapping roles at reset. Check external pull resistors and attached circuits against the datasheet's boot table.

## Variant and layout notes

- On modules with **Octal SPI PSRAM**, pads **28–30** (`IO35`–`IO37`) are connected internally to PSRAM and cannot be used as ordinary external GPIO. This restriction does not automatically extend to every pad through IO38.
- On the **N16R16VA** variant, `IO47` and `IO48` use a **1.8 V** logic domain. Other variants and flash/PSRAM combinations have different pin availability and temperature ratings; select the exact order code before assigning pads.
- Provide a clean 3.3 V supply with local bypassing. Connect ground pads to the host PCB ground plane and follow Espressif's land pattern and antenna keepout guidance. The PCB antenna needs unobstructed clearance at the top of the module.
- The module includes the RF and crystal circuitry, but the host still provides power, reset/enable control, and any USB or peripheral wiring it needs.

See the [Espressif WROOM-1/WROOM-1U datasheet](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) for the pad drawing, order-code matrix, power requirements, and layout dimensions.
