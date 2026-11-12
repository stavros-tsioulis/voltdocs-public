## Overview

The **MIC4608YM** is a 600 V half-bridge gate driver for N-channel MOSFETs or IGBTs. It drives a high-side gate from a floating bootstrap supply and a low-side gate from `VDD`. The two inputs can be controlled independently, or `ST` can select one-PWM control. The device provides undervoltage protection and prevents both gate outputs from being high at the same time.

## Quick reference

| Parameter | Value |
|---|---|
| Package | 14-pin SOIC (`MIC4608YM`) |
| `VDD` operating range | 10–20 V |
| High-side switch-node rating | Up to 600 V repetitive transient |
| Peak output source/sink current | 1 A typical, each output |
| Propagation delay | 450 ns typical, independent-input mode; varies in single-PWM mode |
| Input filter | 200 ns typical |
| Junction temperature | −40 to +125 °C |

## Pinout (SOIC-14, top view)

```text
          ┌──────────────┐
      EN  │ 1         14 │ NC
     VDD  │ 2         13 │ ST
     VDD  │ 3         12 │ LO
      NC  │ 4         11 │ VSS
      HB  │ 5         10 │ LI
      HO  │ 6          9 │ HI
      HS  │ 7          8 │ NC
          └──────────────┘
```

| Pin | Name | Connection or function |
|---|---|---|
| 1 | `EN` | Active-high enable; internal pull-down holds the driver disabled when open. |
| 2, 3 | `VDD` | 10–20 V supply; connect the two pins together. |
| 4, 8, 14 | `NC` | No connection; leave open. |
| 5 | `HB` | High-side floating supply; bootstrap capacitor to `HS`. |
| 6 | `HO` | High-side gate output. |
| 7 | `HS` | High-side source/emitter return and switch node. |
| 9 | `HI` | High-side logic input, or PWM input in single-input mode. |
| 10 | `LI` | Low-side logic input in independent mode. |
| 11 | `VSS` | Driver ground reference. |
| 12 | `LO` | Low-side gate output. |
| 13 | `ST` | Low: independent `HI`/`LI` inputs. High: single PWM at `HI`. |

## Wiring and operation

- Decouple `VDD` to `VSS` with a capacitor greater than 2.2 µF close to the IC. Place the bootstrap capacitor directly between `HB` and `HS`, with a bootstrap diode from `VDD` to `HB`. Select the bootstrap components for the gate charge, switching rate, and allowed voltage drop.
- Drive `EN` high to enable the outputs. `EN`, `HI`, `LI`, and `ST` have internal 300 kΩ pull-downs; a floating `EN` leaves both outputs disabled and a floating `ST` selects independent mode.
- With `ST` low, `HI` controls `HO` and `LI` controls `LO`, subject to internal shoot-through protection. With `ST` high, `HI` selects complementary high-side/low-side switching with internal dead time; `LI` is ignored. The two modes have different propagation delays, so check timing before choosing the PWM frequency.
- Keep the high-current gate and bootstrap loops short. The datasheet specifies 600 V as the repetitive switch-node operating rating; its larger absolute maximum values are not normal operating targets.

Source: [Micrel MIC4608 datasheet](https://www.mouser.com/datasheet/2/268/mchp_s_a0009394158_1-2275131.pdf).
