## Overview

The **DRV8829** (DRV8829PWP) is a high-power single full-bridge brushed DC motor driver integrated circuit developed by Texas Instruments. Built on the same robust 45V power silicon platform as the industry-standard DRV8825 stepper driver, the DRV8829 is engineered to drive high-load brushed DC motors, linear actuators, high-force solenoids, and magnetic clutches requiring up to **$5.0\text{ A}$ peak** or **$3.5\text{ A}$ continuous RMS** current across a wide supply rail of **$8.2\text{ V}$ to $45.0\text{ V}$**.

With typical high-side and low-side MOSFET on-resistances of **$100\text{ m}\Omega$ each at 25 °C**, the DRV8829 incorporates a **PWM current-regulation loop** and selectable slow, fast, or mixed decay. Its five `I0`–`I4` inputs scale the current limit set by `VREF` and the external sense resistor.

## Quick reference

| | |
|---|---|
| **Driver Topology** | High-Current Single Full-Bridge (N-Channel Power MOSFETs) |
| **Motor Supply Voltage ($V_M$)** | $8.2\text{ V}$ to $45.0\text{ V}$ DC |
| **Peak Output Current ($I_{PEAK}$)** | $5.0\text{ A}$ |
| **Continuous RMS Current ($I_{RMS}$)** | $3.5\text{ A}$ (with appropriate PCB thermal heatsinking) |
| **Total MOSFET $R_{DS(ON)}$** | $200\text{ m}\Omega$ typical ($100\text{ m}\Omega$ HS + $100\text{ m}\Omega$ LS at $25^\circ\text{C}$) |
| **Current Regulation** | Built-in fixed off-time PWM current chopper |
| **Decay Modes** | Slow decay, fast decay, and mixed decay (via `DECAY` pin) |
| **Control Interface** | `PHASE` / `ENBL` plus `I0`–`I4` current-scaling inputs |
| **Internal Reference Output** | $+3.3\text{ V}$ LDO output (`V3P3OUT`, up to $1\text{ mA}$) |
| **Package Options** | 28-pin HTSSOP ($9.7\text{mm} \times 4.4\text{mm}$ PWP) with PowerPAD |

## Pin configuration

### PWP 28-pin HTSSOP, top view

```text
              ┌────────────────────────┐
        CP1  1 │                        │ 28  GND
        CP2  2 │                        │ 27  I4
        VCP  3 │                        │ 26  I3
         VM  4 │                        │ 25  I2
       OUT1  5 │                        │ 24  I1
       ISEN  6 │                        │ 23  I0
       OUT2  7 │        DRV8829         │ 22  NC
       OUT2  8 │                        │ 21  ENBL
       ISEN  9 │                        │ 20  PHASE
       OUT1 10 │                        │ 19  DECAY
         VM 11 │                        │ 18  nFAULT
       VREF 12 │                        │ 17  nSLEEP
       VREF 13 │                        │ 16  nRESET
        GND 14 │                        │ 15  V3P3OUT
              └────────────────────────┘
          Exposed underside PowerPAD = GND
```

| Leads | Function |
|---|---|
| 1–3 | Charge-pump flying and reservoir capacitor connections (`CP1`, `CP2`, `VCP`) |
| 4, 11 | `VM` motor supply; connect both to the same 8.2–45 V rail |
| 5, 10 | `OUT1` motor output; join both pins on the PCB |
| 6, 9 | `ISEN` current-sense connection; join both pins on the PCB |
| 7, 8 | `OUT2` motor output; join both pins on the PCB |
| 12, 13 | `VREF` current-control reference; join both pins on the PCB |
| 14, 28, PowerPAD | Ground and thermal return; solder the exposed pad to the ground plane |
| 15 | `V3P3OUT` internal 3.3 V regulator output; bypass with 0.47 µF; 1 mA maximum load |
| 16–21 | `nRESET`, `nSLEEP`, `nFAULT`, `DECAY`, `PHASE`, and `ENBL` control/status signals |
| 22 | No internal connection (`NC`) |
| 23–27 | `I0`–`I4` five-bit winding-current scaling inputs |

See the [TI DRV8829 datasheet](https://www.ti.com/lit/ds/symlink/drv8829.pdf) for capacitor values, input logic thresholds, and board layout.

## Current regulation and control

The external resistor from the joined **ISEN pins 6 and 9** to ground senses bridge current. At the 100% setting of the `I0`–`I4` current scaler, the approximate chopping threshold is:

$$I_{TRIP} = \frac{V_{REF}}{5R_{SENSE}}$$

For example, a 0.1 Ω sense resistor and 1.65 V on the joined **VREF pins 12 and 13** give a nominal 3.3 A threshold. The five digital inputs scale this threshold: `00000` disables the bridge and `11110` or `11111` selects 100%. Current-limit accuracy and thermal performance must be checked against the datasheet for the selected setting.

| Control | Function |
|---|---|
| `nSLEEP` low | Enters low-power sleep mode |
| `nRESET` low | Resets internal logic and disables bridge outputs |
| `ENBL` high | Enables the H-bridge when awake and out of reset |
| `PHASE` high | Drives OUT1 high and OUT2 low |
| `PHASE` low | Drives OUT1 low and OUT2 high |
| `DECAY` low / open / high | Selects slow / mixed / fast current decay |
| `nFAULT` low | Indicates an overcurrent or overtemperature fault; open-drain output needs a pull-up |

## Wiring notes

- Join each pair of like-named **VM, OUT1, OUT2, ISEN, and VREF** leads on the PCB. Connect motor power to VM pins **4 and 11**; place bulk and local ceramic capacitors close to those leads.
- Connect the motor between **OUT1 pins 5/10** and **OUT2 pins 7/8**. Connect the joined **ISEN pins 6/9** to an appropriately rated sense resistor returned to ground.
- Place the charge-pump capacitors on **CP1, CP2, and VCP** and bypass **V3P3OUT pin 15** as shown in the TI reference circuit. V3P3OUT is limited to a 1 mA external load.
- Solder the underside PowerPAD to a ground copper area with thermal vias. Available continuous current depends on board copper, ambient temperature, supply voltage, and thermal design.
- Use TI's [layout and power-supply guidance](https://www.ti.com/lit/ds/symlink/drv8829.pdf) when choosing the sense resistor, capacitor voltage ratings, and PCB routing.
