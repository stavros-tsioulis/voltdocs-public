## Overview

The **GMA-3-R** is Eaton Bussmann's **3 A fast-acting glass cartridge fuse** in the 5 × 20 mm size. Its two metal end caps have no polarity. The part is a one-time overcurrent device: once it opens, replace it after finding the fault. The manufacturer identifies this series as low breaking capacity, so its interrupting rating matters as much as its current rating.

## Quick reference

| Parameter | Value |
|---|---|
| Rated current | 3 A |
| Rated voltage | 250 V AC |
| Interrupting rating | 100 A at 250 V AC; 10 kA at 125 V AC |
| Typical cold resistance | 0.039 Ω, measured below 10% of rated current |
| Typical pre-arcing I²t | 8.8 A²s at Eaton's stated test conditions |
| Maximum voltage drop | 215 mV at rated current and 20 °C |
| Body | 5 × 20 mm glass cartridge with nickel-plated brass end caps |

## Behavior and installation

Install the cartridge in a **5 × 20 mm holder** in series with the conductor being protected. Either end cap can face the supply. Eaton specifies no opening at 100% of rated current, opening within 60 minutes at 135%, and within 2 minutes at 200%. These time-current limits do not mean the fuse trips instantly just above 3 A.

Before replacing it, disconnect power and investigate why it opened. Match the replacement's current, voltage, response, dimensions, and interrupting rating; a glass fuse that fits the holder is not necessarily equivalent. Ensure the prospective fault current does not exceed the applicable interrupting rating. The datasheet's 250 V rating is for **AC**. Eaton's product page separately lists a self-certified **32 V DC** rating; consult the current part documentation and the DC interrupting requirement before using it on a DC circuit.

## Sources

- [Eaton GMA fast-acting glass fuse datasheet](https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/data-sheet/eaton-gma-time-delay-glass-tube-fuses-data-sheet.pdf), GMA-3-R row, construction, and opening limits.
- [Eaton GMA-3-R product page](https://www.eaton.com/de/en-gb/skuPage.GMA-3-R.html), product identification and separately listed DC voltage rating.
