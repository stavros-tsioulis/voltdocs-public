## Overview

The **ESP-12E** is an Ai-Thinker Wi-Fi module built around Espressif's ESP8266EX. It includes a PCB antenna and 4 MB SPI flash in a 22-pad surface-mount package. Its CPU can run at 80 or 160 MHz, and the module supports 2.4 GHz 802.11 b/g/n networking. The ESP-12E is a 3.3 V part; a host board must provide power, boot-strap biasing, and access to the desired I/O.

## Quick reference

| Parameter | Value |
|---|---|
| Package | 22-pad SMD module, about 16 × 24 × 3 mm |
| Supply | 3.0–3.6 V; regulator rated for more than 300 mA |
| CPU clock | 80 MHz, configurable to 160 MHz |
| Flash | 4 MB onboard SPI flash |
| Wi-Fi | 802.11 b/g/n at 2.4 GHz |
| ADC input | 0–1 V at pad 2, 10-bit converter |
| Transmit-current peak | About 300 mA in the Ai-Thinker module specification |
| Operating temperature | −20 to +85 °C in the Ai-Thinker product specification |

## Module pinout (top view, antenna at top)

```text
                    ┌───── antenna ─────┐
             RST   1│                 22│ TXD
             ADC   2│                 21│ RXD
              EN   3│                 20│ IO5
            IO16   4│                 19│ IO4
            IO14   5│                 18│ IO0
            IO12   6│                 17│ IO2
            IO13   7│                 16│ IO15
             VCC   8│                 15│ GND
                    └ 9 10 11 12 13 14 ┘
                      flash-interface pads
```

| Pads | Signal | Use |
|---|---|---|
| 1, 3 | `RST`, `EN` | Keep high to run; pull reset low to restart. |
| 2 | `ADC` | 0–1 V analog input. |
| 4–7 | `IO16`, `IO14`, `IO12`, `IO13` | GPIO; IO14/12/13 are HSPI clock/MISO/MOSI. |
| 8, 15 | `VCC`, `GND` | 3.3 V supply and ground. |
| 9–14 | `CS0`, `MISO`, `IO9`, `IO10`, `MOSI`, `SCLK` | Connections to onboard SPI flash; reserve these pads. |
| 16–18 | `IO15`, `IO2`, `IO0` | Boot-strapping GPIOs. |
| 19, 20 | `IO4`, `IO5` | General-purpose I/O; I²C assignments are software-defined. |
| 21, 22 | `RXD`, `TXD` | UART0 receive/transmit, also GPIO3/GPIO1. |

## Boot and wiring

- For normal flash boot, hold **IO15 low, IO0 high, and IO2 high** while `EN` and `RST` are high. For UART download mode, hold IO0 low instead; the other boot straps stay the same.
- Supply VCC at **pad 8**, not pad 7. Place local 100 nF and bulk capacitance near the module, and size the regulator for Wi-Fi transmit peaks around 300 mA. Ground is **pad 15**.
- Cross-connect UART0 RXD (pad 21) and TXD (pad 22) to the host's TX and RX. These are 3.3 V logic signals. Do not apply 5 V directly to them or to the ADC pad.
- For deep-sleep timed wake-up, connect IO16 to RST through the appropriate wake-up circuit. Keep carrier-board copper and tall components clear of the antenna region according to the module layout guidance.
- Pads 9–14 expose the onboard flash interface. Using them as general I/O can prevent the module from booting or accessing its program flash.

Sources: [Ai-Thinker ESP-12E datasheet](https://docs.ai-thinker.com/_media/esp8266/docs/esp12e_datasheet.pdf) and [Ai-Thinker ESP-12E product specification](https://ecksteinimg.de/Datasheet/AI-Thinker/esp-12e_product_specification_v1.0.pdf).
