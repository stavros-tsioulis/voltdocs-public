## Overview

A **pogo-pin connector** uses spring-loaded plungers to maintain contact with a pad or matching target as two assemblies move together. It is useful for docking, battery contacts, test fixtures, and repeated board-to-board mating. The spring travel compensates for tolerance in the gap and alignment, but the contact pattern and signals are set by the product design.

## Quick reference

| Design variable | Why it matters |
|---|---|
| Working stroke | Ensures contact despite assembly tolerance without bottoming the plunger |
| Spring force | Sets retention and insertion load across all contacts |
| Mating target | Pad area, plating, and shape affect alignment and wear |
| Contact pitch/count | Sets routing density and total mating force |
| Current/resistance | Limits heating and voltage drop per selected contact |

## Design and wiring

Dimension the mechanical stack so each plunger operates within the chosen series' working-travel range. Check both the least-compressed and most-compressed tolerance cases. Keep targets large enough for lateral misalignment, and choose a suitable plating and surface finish for the intended cycle life.

A pogo contact has no default ground, power, or data role. Assign every position in the mating drawing, include an orientation feature where a reversed connection is possible, and size the pin count and routing to the actual electrical load. Mill-Max offers discrete spring pins and matching target connectors in several pitches and mounting styles; use one series' data for force and current rather than applying a generic family value.

## Sources

- [Mill-Max spring-loaded connectors and target applications](https://www.mill-max.com/sites/default/files/external/assets/2017-12/Thru-hole-SMT%20Spring%20%20Connectors.pdf), mating and travel guidance.
- [Mill-Max target-connector selection](https://www.mill-max.com/sites/default/files/external/assets/2017-12/Expanded%20Line%20of%20Mill-Max%20Target%20Connectors.pdf), target geometry and pitch options.
