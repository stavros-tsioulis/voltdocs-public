# MFRC522 v1.0 (MFRC52201HN1)

Original silicon revision of the MFRC522. Same pinout, package (HVQFN32),
electrical envelope, and host interfaces (SPI/I2C/UART) as later revisions.

The pinout depicts the **bare HVQFN-32 IC from above**, not the eight-pin header
found on common RC522 breakout boards. Pins 24–31 have different roles in SPI,
I2C, and UART modes. Select the interface and wire those shared pins according
to the [NXP MFRC522 datasheet](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf).
Connect every supply and ground domain shown in the pinout, and follow the
datasheet's oscillator and antenna matching circuit for OSCIN/OSCOUT,
TX1/TX2, and RX.

Superseded by [version 2.0](../../index.md) (`MFRC52202HN1`), which improves
reader-IC stability under rough conditions, adds a timer prescaler, and fixes
CRC handling when `RxMultiple` is set.
