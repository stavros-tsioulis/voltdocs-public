## Overview

The **MF-R050** is a Bourns Multifuse radial through-hole polymer PTC protector. It is a **resettable current limiter** placed in series with a low-voltage DC load, rather than a one-time fuse. Its 0.50 A hold and 1.00 A trip values apply at 23 °C; MF-R010 and MF-R090 are different current ratings.

## Quick reference

| Parameter | Value |
|---|---|
| Hold current, 23 °C | 0.50 A |
| Trip current, 23 °C | 1.00 A |
| Maximum voltage | 60 V DC |
| Maximum fault current | 40 A |
| Initial resistance at 23 °C | 0.41–0.77 Ω |
| Maximum resistance one hour after trip | 1.17 Ω |
| Maximum trip time | 4.0 s at 2.5 A |
| Typical tripped power | 0.75 W |
| Package | Two nonpolarized radial leads |

## Application

Put either lead in the protected supply path and connect the other to the downstream load. During a fault the device heats, its resistance rises, and the current falls; it does not become a perfect open circuit. Remove the fault and allow cooling for reset. Provide the appropriate upstream protection if a hard disconnection is required.

The current limits change substantially with temperature. Bourns lists **0.41 A hold / 0.82 A trip at 40 °C** and **0.20 A hold / 0.40 A trip at 85 °C**. Use the temperature table and trip curves for the maximum board temperature, expected inrush, and fault current. Check that the normal operating current stays below the derated hold value.

## Layout and selection

The radial body generates heat while tripped; keep it clear of heat-sensitive parts and use Bourns' dimensional drawing for hole spacing. Its **60 V DC** limit and 40 A fault-current figure must both suit the circuit. Its hold current alone does not make it interchangeable with the 6 V surface-mount 1206L050YR.

## Source

- [Bourns MF-R series datasheet](https://www.bourns.com/docs/product-datasheets/mf-r.pdf), MF-R050 electrical row, temperature rerating, trip curves, and dimensions.
