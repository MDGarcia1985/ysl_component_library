<!-- Generated from definition.yml; SHA-256: 261d62dd6f0baf239e8fdd56d63ff1fba55e34a1956afd909afa0cb697184644. Do not edit manually. -->
# Seeed Studio Wio-SX1262 for XIAO (113010003)

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | seeed/wio-sx1262-for-xiao |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | Seeed Studio |
| Legacy aliases | seeed_wio_sx1262_for_xiao, 113010003 |
| Named pin records | 15 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** rf

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| radio_frequency | documented | dimension: frequency; unit: MHz; rating kind: operating; min: 862; max: 930 | [Wio-SX1262 for XIAO product](https://www.seeedstudio.com/Wio-SX1262-for-XIAO-p-6379.html) |
| radio_supply_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.3 | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| transmit_power | derived | dimension: power; unit: mW; rating kind: unspecified; value: 158.489319 | [Wio-SX1262 for XIAO product](https://www.seeedstudio.com/Wio-SX1262-for-XIAO-p-6379.html) |
| header_pitch | documented | dimension: length; unit: mm; rating kind: nominal; value: 2.54 | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| assembly_variant | documented | Two 7-position pin headers; do not assume the ESP32-S3 board-to-board kit has the same physical connector. | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| spi | spi | Not specified | sck: SCK; miso: MISO; mosi: MOSI; cs: NSS | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| control | gpio | Not specified | reset: RST; interrupt: DIO1; busy: BUSY; rf switch: RF_SW1 | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| rf | custom | Not specified | rf: RF_CONNECTOR | [Wio-SX1262 module datasheet](https://files.seeedstudio.com/products/SenseCAP/Wio_SX1262/Wio-SX1262_Module_Datasheet.pdf) |
| power | power | Not specified | supply: 3V3; ground: GND | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| J1 | header | 7 | Not specified | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| J2 | header | 7 | Not specified | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |

## Pin tables

### J1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D0 | 1 | D0 |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| DIO1 | 2 | DIO1 |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| RST | 3 | RST |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| BUSY | 4 | BUSY |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| NSS | 5 | NSS |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| RF_SW1 | 6 | RF_SW1 |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| J1_NC | 7 | J1_NC |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |

### J2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIN | 1 | VIN |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| GND | 2 | GND |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| 3V3 | 3 | 3V3 |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| MOSI | 4 | MOSI |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| MISO | 5 | MISO |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| SCK | 6 | SCK |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |
| J2_NC | 7 | J2_NC |  |  |  |  | [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf) |

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RF_CONNECTOR | Not specified | IPEX |  | rf |  |  | [Wio-SX1262 module datasheet](https://files.seeedstudio.com/products/SenseCAP/Wio_SX1262/Wio-SX1262_Module_Datasheet.pdf) |

## Constraints and known issues

### antenna

**warning:** Connect a suitable antenna before transmitting.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### pin_header

**warning:** This definition is for the pin-header expansion only; the B2B version in the ESP32-S3 kit is a separate mechanical configuration.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [Wio-SX1262 for XIAO product](https://www.seeedstudio.com/Wio-SX1262-for-XIAO-p-6379.html)
- schematic: [Wio-SX1262 for XIAO V1.0 schematic](https://files.seeedstudio.com/products/113010003/Wio-SX1262%20for%20XIAO%20V1.0.pdf)
- module_datasheet: [Wio-SX1262 module datasheet](https://files.seeedstudio.com/products/SenseCAP/Wio_SX1262/Wio-SX1262_Module_Datasheet.pdf)
- kit: [XIAO nRF52840 and Wio-SX1262 kit hardware](https://wiki.seeedstudio.com/xiao_nrf52840%26_wio_SX1262_kit_for_meshtastic/)
- esp_kit: [XIAO ESP32-S3 Wio-SX1262 kit hardware](https://wiki.seeedstudio.com/wio_sx1262_with_xiao_esp32s3_kit/)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
