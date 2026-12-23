<!-- Generated from definition.yml; SHA-256: 36ea04b1282060643b8a89ec5e39f48afd2decff4414d582e909182a13a2da2c. Do not edit manually. -->
# Seeed Studio XIAO ESP32-S3

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | seeed/xiao-esp32s3 |
| Schema version | 1.0.0 |
| Kind | board |
| Manufacturer | Seeed Studio |
| Legacy aliases | seeed_xiao_esp32s3 |
| Named pin records | 14 |
| Interfaces | 4 |
| Verification | not_verified |

**Declared pin capabilities:** adc, gpio, ground_reference, i2c_scl, i2c_sda, power, spi_miso, spi_mosi, spi_sck, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| logic_voltage | documented | dimension: voltage; unit: V; rating kind: operating; nominal: 3.3 | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| lo_ra_onboard | documented | no | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| wifi | documented | 2.4 GHz Wi-Fi | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| bluetooth | documented | Bluetooth LE | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |

## Processors

### mcu

**Model:** ESP32-S3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | tx: D6; rx: D7 | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| i2c | i2c | Not specified | sda: D4; scl: D5 | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| spi | spi | Not specified | sck: D8; miso: D9; mosi: D10 | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| power | power | Not specified | vbus: VBUS; ground: GND; regulated output: 3V3 | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| LEFT | header | 7 | Not specified | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| RIGHT | header | 7 | Not specified | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D0 | Not specified | GPIO1 |  | gpio, adc |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D1 | Not specified | GPIO2 |  | gpio, adc |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D2 | Not specified | GPIO3 |  | gpio, adc |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D3 | Not specified | GPIO4 |  | gpio, adc |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D4 | Not specified | GPIO5 |  | gpio, adc, i2c_sda |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D5 | Not specified | GPIO6 |  | gpio, adc, i2c_scl |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D6 | Not specified | GPIO43 |  | gpio, uart_tx |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D7 | Not specified | GPIO44 |  | gpio, uart_rx |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D8 | Not specified | GPIO7 |  | gpio, adc, spi_sck |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D9 | Not specified | GPIO8 |  | gpio, adc, spi_miso |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| D10 | Not specified | GPIO9 |  | gpio, adc, spi_mosi |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| VBUS | Not specified | 5V |  | power | 5V |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| GND | Not specified | GND |  | ground_reference |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| 3V3 | Not specified | 3V3_OUT |  | power |  |  | [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |

## Constraints and known issues

### logic

**warning:** Use 3.3 V IO; verify tolerance and power direction before interfacing.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [XIAO ESP32-S3 hardware pin mapping](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
