# Entries with missing or incomplete information

Audit of 838 entry manifests, including historical revisions. This checks content placeholders and local pinout structure; electrical values and external URLs still require manufacturer verification.

- **0 draft templates** have empty specifications, sources, and body sections.
- **25 published or deprecated manifests** have numbered placeholder pin names and descriptions.
- **5 published or deprecated manifests** have descriptions such as `Pin SW`.
- **0 published or deprecated manifests** have missing or malformed pinout structure.
- **0 published or deprecated manifests** have unsupported pin types or directions.

**Unique entries flagged: 30.**

## Empty draft templates

## Numbered placeholder pinouts

These files still need actual signal names, descriptions, and package verification.

- [DRV8301 — 3-Phase BLDC Gate Driver with Buck Regulator](entries/modules/drivers/drv8301/entry.yaml)
- [DRV8302 — 3-Phase BLDC Gate Driver with Buck Regulator (Hardware Mode)](entries/modules/drivers/drv8302/entry.yaml)
- [DRV8829 — 5A High-Current Single Brushed-DC Motor Driver](entries/modules/drivers/drv8829/entry.yaml)
- [DRV8880 — Stepper Motor Driver with AutoTune](entries/modules/drivers/drv8880/entry.yaml)
- [LT3476 — High-Current Quad Output DC/DC LED Driver](entries/modules/drivers/lt3476/entry.yaml)
- [LT3743 — High-Current Synchronous Step-Down LED Driver Controller (Up to 20A)](entries/modules/drivers/lt3743/entry.yaml)
- [LV8729 — High Microstepping (1/128) Stepper Motor Driver](entries/modules/drivers/lv8729/entry.yaml)
- [MBI6001 — High-Voltage Constant-Current AC Mains LED Driver](entries/modules/drivers/mbi6001/entry.yaml)
- [TB6560 — 3.5A Bipolar Stepper Motor Driver](entries/modules/drivers/tb6560/entry.yaml)
- [TLC5947 — 24-Channel 12-Bit PWM Constant-Current LED Driver](entries/modules/drivers/tlc5947/entry.yaml)
- [TMC2130 — Silent Stepper Motor Driver with SPI and StallGuard2](entries/modules/drivers/tmc2130/entry.yaml)
- [TMC2208 — Ultra-Silent Stepper Motor Driver IC / Module](entries/modules/drivers/tmc2208/entry.yaml)
- [TMC2209 — Ultra-Silent Stepper Motor Driver with StallGuard4](entries/modules/drivers/tmc2209/entry.yaml)
- [VNH2SP30 — 30A Full-Bridge Automotive Motor Driver IC](entries/modules/drivers/vnh2sp30/entry.yaml)
- [ATmega2560 — 8-Bit AVR Microcontroller with 256KB Flash](entries/modules/mcu/atmega2560/entry.yaml)
- [ATmega32U4 — 8-Bit AVR Microcontroller with USB 2.0](entries/modules/mcu/atmega32u4/entry.yaml)
- [ESP32-C3 — Single-Core 32-Bit RISC-V Wi-Fi & BLE 5.0 SoC](entries/modules/mcu/esp32-c3/entry.yaml)
- [nRF52832 — ARM Cortex-M4 BLE & 2.4GHz Wireless SoC](entries/modules/mcu/nrf52832/entry.yaml)
- [RP2350 — Dual-Core Cortex-M33 / Hazard3 RISC-V Microcontroller IC](entries/modules/mcu/rp2350/entry.yaml)
- [STM32F401CCU6 — ARM Cortex-M4 32-Bit Microcontroller](entries/modules/mcu/stm32f401ccu6/entry.yaml)
- [STM32G030F6P6 — Mainstream ARM Cortex-M0+ 32-Bit MCU (64MHz, 32KB Flash)](entries/modules/mcu/stm32g030f6p6/entry.yaml)
- [LTC3780EG — High-Power Synchronous 4-Switch Buck-Boost Controller](entries/modules/power/ltc3780/entry.yaml)
- [MFRC522 — 13.56 MHz Contactless Reader IC (v1.0)](entries/modules/rfid-nfc/mfrc522/revisions/1.0/entry.yaml)
- [ESP32-S3-WROOM-1 — Wi-Fi + Bluetooth 5 (LE) MCU Module with Vector Instructions](entries/modules/wireless/esp32-s3-wroom-1/entry.yaml)
- [nRF24L01 — 2.4 GHz Single-Chip RF Transceiver (Original)](entries/modules/wireless/nrf24l01/revisions/1.0/entry.yaml)

## Pinouts with placeholder descriptions

These pin names have no useful descriptions; their electrical roles and limits need checking against primary sources.

- [ATmega644P — 8-Bit AVR Microcontroller with 64KB Flash (DIP-40)](entries/modules/mcu/atmega644p/entry.yaml)
- [PIC16F877A — 8-Bit CMOS Flash Microcontroller](entries/modules/mcu/pic16f877a/entry.yaml)
- [PIC18F4550 — High-Performance 8-Bit Flash USB Microcontroller (DIP-40)](entries/modules/mcu/pic18f4550/entry.yaml)
- [PY32F002A — Sub-$0.10 32-Bit ARM Cortex-M0+ Microcontroller (Wide 1.7V–5.5V)](entries/modules/mcu/py32f002a/entry.yaml)
- [ESP-12E — 2.4GHz Wi-Fi IoT Module (ESP8266EX with 4MB Flash)](entries/modules/wireless/esp-12e/entry.yaml)

## Audit criteria

- Draft templates require empty `fields` and `assets` plus an empty body bullet.
- Pinout checks read each published or deprecated manifest's declared JSON files and apply the repository's PINOUT.md value sets.
- Historical revisions under `revisions/` are included so their reader-facing pinouts are checked too.
