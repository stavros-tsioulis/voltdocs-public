## Overview

The **STM32G030F6P6** is a 64 MHz Arm Cortex-M0+ microcontroller with 32 KB flash, 8 KB SRAM, a 12-bit ADC, timers, and USART, SPI, and I²C peripherals. It operates from 2.0–3.6 V in a 20-pin TSSOP package.

Several silicon port pads are **bonded to the same package lead** in this small package. A label such as `PB0/PB1/PB2/PA8` means one external pin, not four independent pins. Configure the connected ports so they do not drive conflicting levels. Some peripheral combinations available on larger packages are therefore unavailable at the same time on this part.

## Quick reference

| Parameter | Value |
|---|---|
| Package | TSSOP-20 (`STM32G030F6P6`) |
| Core / clock | Arm Cortex-M0+ / up to 64 MHz |
| Flash / SRAM | 32 KB / 8 KB |
| Supply | 2.0–3.6 V |
| External GPIO-capable leads | 17 excluding `NRST`; some leads bond multiple internal ports |
| ADC | 12-bit, up to 2.5 MSps under datasheet conditions |
| Programming/debug | SWDIO on pin 18, SWCLK on pin 19, plus supply and ground |

## Pinout (TSSOP-20, top view)

```text
                 ┌─────────────────────┐
         PB7/PB8 │ 1                20 │ PB3/PB4/PB5/PB6
        PB9/PC14 │ 2                19 │ PA14/PA15 (SWCLK/BOOT0)
            PC15 │ 3                18 │ PA13 (SWDIO)
        VDD/VDDA │ 4                17 │ PA12[PA10]
        VSS/VSSA │ 5                16 │ PA11[PA9]
            NRST │ 6                15 │ PB0/PB1/PB2/PA8
             PA0 │ 7                14 │ PA7
             PA1 │ 8                13 │ PA6
             PA2 │ 9                12 │ PA5
             PA3 │10                11 │ PA4
                 └─────────────────────┘
```

| Pin(s) | Signal | Function or caution |
|---|---|---|
| 1 | `PB7/PB8` | Shared lead; I²C, USART, SPI, timer, or GPIO functions depend on selected port. |
| 2 | `PB9/PC14` | Shared lead; `PC14` can be 32 kHz oscillator input. |
| 3 | `PC15` | GPIO or 32 kHz oscillator output; limited output drive. |
| 4, 5 | `VDD/VDDA`, `VSS/VSSA` | Combined digital/analog supply and return. |
| 6 | `NRST` | Active-low reset. |
| 7–10 | `PA0`–`PA3` | ADC_IN0–3; USART2 and SPI options. |
| 11–14 | `PA4`–`PA7` | ADC_IN4–7; SPI and timer options. |
| 15 | `PB0/PB1/PB2/PA8` | One lead shared by four port pads; ADC_IN8–10 or timer functions. |
| 16, 17 | `PA11[PA9]`, `PA12[PA10]` | PA9/PA10 can be remapped to these leads by SYSCFG. |
| 18, 19 | `PA13`, `PA14/PA15` | SWDIO and SWCLK at reset; pin 19 also exposes BOOT0 through PA14. |
| 20 | `PB3/PB4/PB5/PB6` | One lead shared by four port pads; choose the required function. |

## Wiring notes

- Bypass `VDD/VDDA` (pin 4) to `VSS/VSSA` (pin 5) close to the chip, following ST's power-supply layout guidance.
- Reserve `PA13` (pin 18) and `PA14` (pin 19) for SWD while developing. Expose `NRST` and ground on the programming connector to support recovery if firmware reconfigures the debug pins.
- Check the pin assignment table before using any shared lead. The slash-separated port names are bonded together internally; configuring two as opposing outputs can create contention. The square-bracket PA9/PA10 names indicate optional remapping to PA11/PA12.
- Use only the pins and alternate functions actually present on the TSSOP-20 package. Family-wide counts for ADC channels, GPIOs, I²C, and SPI include larger packages and do not guarantee simultaneous access on this device.

Source: [STMicroelectronics STM32G030x6/x8 datasheet](https://www.st.com/resource/en/datasheet/stm32g030f6.pdf).
