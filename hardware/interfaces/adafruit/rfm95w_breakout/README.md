<!-- Generated from definition.yml; SHA-256: 47a19d0b581f94c13d1f725848c9d721e6080073a7169a301751a299ce106fa4. Do not edit manually. -->
# Adafruit RFM95W LoRa radio breakout (3072)

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | adafruit/rfm95w-breakout |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | Adafruit |
| Legacy aliases | adafruit_rfm95w_breakout, adafruit_3072 |
| Named pin records | 15 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** ground_reference, interrupt, power_input, radio_dio, regulator_enable, reset, rf, spi_chip_select, spi_miso, spi_mosi, spi_sck

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| frequency_bands | documented | dimension: frequency; unit: MHz; rating kind: nominal; values: 868, 915 | [RFM95W breakout product 3072](https://www.adafruit.com/product/3072) |
| required_supply_capability | documented | dimension: current; unit: mA; rating kind: minimum; min: 150; conditions: Host power supply capability for radio current peaks; not continuous consumption. | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| input_logic_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 3; max: 5 | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| miso_logic_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.3 | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| board_width | documented | dimension: length; unit: mm; rating kind: operating; value: 25 | [RFM95W breakout product 3072](https://www.adafruit.com/product/3072) |
| board_length | documented | dimension: length; unit: mm; rating kind: operating; value: 29 | [RFM95W breakout product 3072](https://www.adafruit.com/product/3072) |
| board_thickness | documented | dimension: length; unit: mm; rating kind: operating; value: 4 | [RFM95W breakout product 3072](https://www.adafruit.com/product/3072) |
| antenna_included | documented | no | [RFM95W breakout product 3072](https://www.adafruit.com/product/3072) |
| radio_family | documented | RFM95W / SX127x | [RFM95W breakout product 3072](https://www.adafruit.com/product/3072) |
| supply_voltage | unknown | Product and family guide describe different supply ranges; consult revision schematic and use a verified supply. | No source citation |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| spi | spi | Not specified | sck: SCK; miso: MISO; mosi: MOSI; cs: CS | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| control | gpio | Not specified | reset: RST; enable: EN; interrupt: G0 | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| rf | custom | Not specified | rf: ANT | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| power | power | Not specified | supply: VIN; ground: GND | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIN | Not specified | VIN |  | power_input |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| GND | Not specified | GND |  | ground_reference |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| EN | Not specified | EN |  | regulator_enable |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| SCK | Not specified | SCK |  | spi_sck |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| MISO | Not specified | MISO |  | spi_miso |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| MOSI | Not specified | MOSI |  | spi_mosi |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| CS | Not specified | CS |  | spi_chip_select |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| RST | Not specified | RST |  | reset |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| G0 | Not specified | G0 |  | interrupt |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| G1 | Not specified | G1 |  | radio_dio |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| G2 | Not specified | G2 |  | radio_dio |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| G3 | Not specified | G3 |  | radio_dio |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| G4 | Not specified | G4 |  | radio_dio |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| G5 | Not specified | G5 |  | radio_dio |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |
| ANT | Not specified | ANT |  | rf |  |  | [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts) |

## Constraints and known issues

### antenna

**warning:** Install a frequency-matched antenna before transmission.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### logic

**warning:** G0–G5 use 3.3 V logic; G1–G5 have no level shifting. MISO is 3.3 V.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### reset

**warning:** Family guide reset wording is ambiguous; verify reset polarity against the exact radio and schematic before driving RST.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [RFM95W breakout product 3072](https://www.adafruit.com/product/3072)
- pinout: [RadioFruit breakout pinout](https://learn.adafruit.com/adafruit-rfm69hcw-and-rfm96-rfm95-rfm98-lora-packet-padio-breakouts/pinouts)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
