## Overview

The original **nRF24L01** uses Nordic's Enhanced ShockBurst packet engine in a QFN-20 package. The pinout here is the bare IC, viewed from above; common eight-pin radio modules have a different connector pinout.

### Key differences from nRF24L01+ (v2.0)

- **Air Data Rates:** Supports 1 Mbps and 2 Mbps only. Does **not** support the 250 kbps low-rate long-range mode.
- **RF Sensitivity:** -85 dBm @ 1 Mbps / -82 dBm @ 2 Mbps (compared to -94 dBm @ 250 kbps on nRF24L01+).
- **SPI Speed:** Max 8 MHz SPI clock (upgraded to 10 MHz on nRF24L01+).
- **Signal Detection:** The original part uses a carrier-detect register (`CD`), while the nRF24L01+ uses a Received Power Detector (`RPD`) register. The original **does support** dynamic payload length (`DYNPD`) and selective acknowledgments, as described in Nordic's product specification.

The QFN-20 has four VSS ground pads, three VDD supply pads, a separate **VDD_PA** output for its RF network, and a **DVDD** decoupling output. Follow the [Nordic nRF24L01 product specification](https://devzone.nordicsemi.com/cfs-file/__key/support-attachments/beef5d1b77644c448dabff31668f3a47-aad1a46f307945a7b0204fd969e86bdf/content.pdf) when laying out the crystal and antenna matching network.

Superseded by current [revision 2.0 (nRF24L01+)](../../index.md).
